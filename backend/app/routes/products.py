from functools import wraps
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Product, Category, User

products_bp = Blueprint('products', __name__, url_prefix='/api/products')


def admin_required(func):
    """管理者のみアクセス可能なエンドポイント用デコレータ"""
    @wraps(func)
    @jwt_required()
    def wrapper(*args, **kwargs):
        current_user = User.query.get(get_jwt_identity())
        if not current_user or not current_user.is_admin:
            return jsonify({'success': False, 'error': '管理者権限が必要です'}), 403
        return func(*args, **kwargs)
    return wrapper


# ========== ユーザー向けエンドポイント ==========

@products_bp.route('', methods=['GET'])
def get_products():
    """商品一覧取得"""
    category_id = request.args.get('category_id', type=int)
    keyword = request.args.get('keyword', '')
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 20, type=int)
    sort = request.args.get('sort', 'created_desc')
    
    query = Product.query.filter_by(is_active=True)
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    if keyword:
        query = query.filter(db.or_(
            Product.name.contains(keyword),
            Product.description.contains(keyword)
        ))
    
    # ソート
    if sort == 'price_asc':
        query = query.order_by(Product.price.asc())
    elif sort == 'price_desc':
        query = query.order_by(Product.price.desc())
    elif sort == 'name_asc':
        query = query.order_by(Product.name.asc())
    elif sort == 'name_desc':
        query = query.order_by(Product.name.desc())
    else:  # created_desc
        query = query.order_by(Product.created_at.desc())
    
    total_items = query.count()
    total_pages = (total_items + limit - 1) // limit
    
    products = query.offset((page - 1) * limit).limit(limit).all()
    
    return jsonify({
        'success': True,
        'data': {
            'products': [p.to_dict() for p in products],
            'pagination': {
                'current_page': page,
                'total_pages': total_pages,
                'total_items': total_items,
                'items_per_page': limit
            }
        }
    }), 200


@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """商品詳細取得"""
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'success': False, 'error': '商品が見つかりません'}), 404
    
    return jsonify({
        'success': True,
        'data': {'product': product.to_dict()}
    }), 200


@products_bp.route('/search', methods=['GET'])
def search_products():
    """商品検索"""
    keyword = request.args.get('keyword', '')
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 20, type=int)
    
    if not keyword:
        return jsonify({'success': False, 'error': 'キーワードを入力してください'}), 400
    
    query = Product.query.filter_by(is_active=True).filter(
        db.or_(
            Product.name.contains(keyword),
            Product.description.contains(keyword)
        )
    )
    
    total_items = query.count()
    total_pages = (total_items + limit - 1) // limit
    
    products = query.offset((page - 1) * limit).limit(limit).all()
    
    return jsonify({
        'success': True,
        'data': {
            'products': [p.to_dict() for p in products],
            'pagination': {
                'current_page': page,
                'total_pages': total_pages,
                'total_items': total_items,
                'items_per_page': limit
            }
        }
    }), 200


@products_bp.route('/categories', methods=['GET'])
def get_categories():
    """カテゴリ一覧取得"""
    categories = Category.query.filter_by(is_active=True).order_by(Category.sort_order).all()
    
    return jsonify({
        'success': True,
        'data': {
            'categories': [c.to_dict() for c in categories]
        }
    }), 200


# ========== 管理者向けエンドポイント ==========

@products_bp.route('/admin', methods=['GET'])
@admin_required
def admin_get_products():
    """管理者用商品一覧取得"""
    products = Product.query.order_by(Product.created_at.desc()).all()
    return jsonify({'success': True, 'data': {'products': [p.to_dict() for p in products]}}), 200


@products_bp.route('/admin/<int:product_id>', methods=['GET'])
@admin_required
def admin_get_product(product_id):
    """管理者用商品詳細取得"""
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'success': False, 'error': '商品が見つかりません'}), 404
    return jsonify({'success': True, 'data': {'product': product.to_dict()}}), 200


@products_bp.route('/admin', methods=['POST'])
@admin_required
def admin_create_product():
    """管理者用商品作成"""
    try:
        data = request.get_json() or {}
        
        # 检查必需字段
        if not data.get('name'):
            return jsonify({'success': False, 'error': '商品名は必須です'}), 400
        if 'price' not in data:
            return jsonify({'success': False, 'error': '価格は必須です'}), 400
        if not data.get('category_id'):
            return jsonify({'success': False, 'error': 'カテゴリは必須です'}), 400
        if 'stock' not in data:
            return jsonify({'success': False, 'error': '在庫数は必須です'}), 400
        
        # 类型转换
        try:
            price = float(data['price'])
            stock = int(data['stock'])
            category_id = int(data['category_id'])
        except (ValueError, TypeError):
            return jsonify({'success': False, 'error': 'データ形式が無効です'}), 422
        
        # 数据验证
        if price < 0:
            return jsonify({'success': False, 'error': '価格は0以上である必要があります'}), 422
        if stock < 0:
            return jsonify({'success': False, 'error': '在庫数は0以上である必要があります'}), 422
        if category_id <= 0:
            return jsonify({'success': False, 'error': 'カテゴリIDが無効です'}), 422
        
        # 验证分类存在
        category = Category.query.get(category_id)
        if not category:
            return jsonify({'success': False, 'error': 'カテゴリが存在しません'}), 404
        
        # 创建商品
        product = Product(
            name=str(data.get('name', '')).strip(),
            description=str(data.get('description', '')).strip(),
            price=price,
            category_id=category_id,
            image_url=str(data.get('image_url', '')).strip(),
            stock=stock,
            is_active=bool(data.get('is_active', True))
        )
        
        db.session.add(product)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '商品を作成しました',
            'data': {'product': product.to_dict()}
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': f'エラーが発生しました: {str(e)}'}), 500


@products_bp.route('/admin/<int:product_id>', methods=['PUT'])
@admin_required
def admin_update_product(product_id):
    """管理者用商品更新"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'success': False, 'error': '商品が見つかりません'}), 404

        data = request.get_json() or {}
        
        # 更新名称
        if 'name' in data and data['name']:
            product.name = str(data['name']).strip()
        
        # 更新说明
        if 'description' in data:
            product.description = str(data['description']).strip()
        
        # 更新价格
        if 'price' in data:
            try:
                price = float(data['price'])
                if price < 0:
                    return jsonify({'success': False, 'error': '価格は0以上である必要があります'}), 422
                product.price = price
            except (ValueError, TypeError):
                return jsonify({'success': False, 'error': '価格形式が無効です'}), 422
        
        # 更新分类
        if 'category_id' in data:
            try:
                category_id = int(data['category_id'])
                if category_id <= 0:
                    return jsonify({'success': False, 'error': 'カテゴリIDが無効です'}), 422
                category = Category.query.get(category_id)
                if not category:
                    return jsonify({'success': False, 'error': 'カテゴリが存在しません'}), 404
                product.category_id = category_id
            except (ValueError, TypeError):
                return jsonify({'success': False, 'error': 'カテゴリID形式が無効です'}), 422
        
        # 更新图片URL
        if 'image_url' in data:
            product.image_url = str(data['image_url']).strip()
        
        # 更新库存
        if 'stock' in data:
            try:
                stock = int(data['stock'])
                if stock < 0:
                    return jsonify({'success': False, 'error': '在庫数は0以上である必要があります'}), 422
                product.stock = stock
            except (ValueError, TypeError):
                return jsonify({'success': False, 'error': '在庫数形式が無効です'}), 422
        
        # 更新是否启用
        if 'is_active' in data:
            product.is_active = bool(data['is_active'])
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '商品を更新しました',
            'data': {'product': product.to_dict()}
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': f'エラーが発生しました: {str(e)}'}), 500


@products_bp.route('/admin/<int:product_id>', methods=['DELETE'])
@admin_required
def admin_delete_product(product_id):
    """管理者用商品削除"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'success': False, 'error': '商品が見つかりません'}), 404

        db.session.delete(product)
        db.session.commit()
        
        return jsonify({'success': True, 'message': '商品を削除しました'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': f'削除エラー: {str(e)}'}), 500
