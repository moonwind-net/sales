from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Order, OrderItem, CartItem, Address, User
from datetime import datetime
import uuid

orders_bp = Blueprint('orders', __name__, url_prefix='/api/orders')

def generate_order_number():
    """注文番号生成"""
    return f"ORD-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"

@orders_bp.route('', methods=['POST'])
@jwt_required()
def create_order():
    """注文作成"""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'success': False, 'error': 'ユーザーが見つかりません'}), 404
    
    data = request.get_json()
    
    # バリデーション
    if not data or not data.get('address_id') or not data.get('payment_method'):
        return jsonify({'success': False, 'error': '住所と支払い方法は必須です'}), 400
    
    # 住所確認
    address = Address.query.filter_by(id=data['address_id'], user_id=user_id).first()
    if not address:
        return jsonify({'success': False, 'error': '住所が見つかりません'}), 404
    
    # カート内容を取得
    cart_items = CartItem.query.filter_by(user_id=user_id).all()
    if not cart_items:
        return jsonify({'success': False, 'error': 'カートが空です'}), 400
    
    # 注文を作成
    total_amount = 0
    order_items_data = []
    
    try:
        for cart_item in cart_items:
            subtotal = float(cart_item.product.price) * cart_item.quantity
            total_amount += subtotal
            
            order_items_data.append({
                'product_id': cart_item.product_id,
                'product_name': cart_item.product.name,
                'unit_price': float(cart_item.product.price),
                'quantity': cart_item.quantity,
                'subtotal': subtotal
            })
        
        order = Order(
            order_number=generate_order_number(),
            user_id=user_id,
            address_id=address.id,
            total_amount=total_amount,
            payment_method=data['payment_method'],
            status='confirmed',
            notes=data.get('notes', '')
        )
        
        db.session.add(order)
        db.session.flush()  # IDを取得するためのフラッシュ
        
        # 注文明細を作成
        for item_data in order_items_data:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item_data['product_id'],
                product_name=item_data['product_name'],
                unit_price=item_data['unit_price'],
                quantity=item_data['quantity'],
                subtotal=item_data['subtotal']
            )
            db.session.add(order_item)
        
        # カートをクリア
        CartItem.query.filter_by(user_id=user_id).delete()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '注文しました',
            'data': {
                'order': order.to_dict()
            }
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@orders_bp.route('', methods=['GET'])
@jwt_required()
def get_orders():
    """注文履歴一覧取得"""
    user_id = get_jwt_identity()
    status = request.args.get('status')
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 20, type=int)
    sort = request.args.get('sort', 'ordered_desc')
    
    query = Order.query.filter_by(user_id=user_id)
    
    if status:
        query = query.filter_by(status=status)
    
    # ソート
    if sort == 'ordered_asc':
        query = query.order_by(Order.ordered_at.asc())
    elif sort == 'amount_asc':
        query = query.order_by(Order.total_amount.asc())
    elif sort == 'amount_desc':
        query = query.order_by(Order.total_amount.desc())
    else:  # ordered_desc
        query = query.order_by(Order.ordered_at.desc())
    
    total_items = query.count()
    total_pages = (total_items + limit - 1) // limit
    
    orders = query.offset((page - 1) * limit).limit(limit).all()
    
    return jsonify({
        'success': True,
        'data': {
            'orders': [o.to_dict(include_items=True) for o in orders],
            'pagination': {
                'current_page': page,
                'total_pages': total_pages,
                'total_items': total_items,
                'items_per_page': limit
            }
        }
    }), 200

@orders_bp.route('/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    """注文詳細取得"""
    user_id = get_jwt_identity()
    order = Order.query.filter_by(id=order_id, user_id=user_id).first()
    
    if not order:
        return jsonify({'success': False, 'error': '注文が見つかりません'}), 404
    
    return jsonify({
        'success': True,
        'data': {'order': order.to_dict(include_items=True)}
    }), 200

@orders_bp.route('/statistics', methods=['GET'])
@jwt_required()
def get_statistics():
    """統計情報取得"""
    user_id = get_jwt_identity()
    orders = Order.query.filter_by(user_id=user_id, status='confirmed').all()
    
    total_spend = sum(float(o.total_amount) for o in orders)
    order_count = len(orders)
    avg_spend = total_spend / order_count if order_count > 0 else 0
    
    # カテゴリ別統計
    category_stats = {}
    for order in orders:
        for item in order.items:
            category_name = item.product.category.name
            if category_name not in category_stats:
                category_stats[category_name] = {'count': 0, 'total': 0}
            category_stats[category_name]['count'] += item.quantity
            category_stats[category_name]['total'] += float(item.subtotal)
    
    return jsonify({
        'success': True,
        'data': {
            'total_spend': total_spend,
            'order_count': order_count,
            'avg_spend': avg_spend,
            'category_stats': category_stats
        }
    }), 200

@orders_bp.route('/<int:order_id>/address', methods=['GET', 'POST'])
@jwt_required()
def manage_address(order_id):
    """住所追加・取得"""
    user_id = get_jwt_identity()
    
    if request.method == 'GET':
        addresses = Address.query.filter_by(user_id=user_id).all()
        return jsonify({
            'success': True,
            'data': {'addresses': [a.to_dict() for a in addresses]}
        }), 200
    
    # POST: 新しい住所を追加
    data = request.get_json()
    required_fields = ['postal_code', 'prefecture', 'city', 'address_line1', 'phone']
    
    if not all(field in data for field in required_fields):
        return jsonify({'success': False, 'error': '必須フィールドが不足しています'}), 400
    
    address = Address(
        user_id=user_id,
        postal_code=data['postal_code'],
        prefecture=data['prefecture'],
        city=data['city'],
        address_line1=data['address_line1'],
        address_line2=data.get('address_line2'),
        phone=data['phone'],
        is_default=data.get('is_default', False)
    )
    
    try:
        db.session.add(address)
        db.session.commit()
        return jsonify({
            'success': True,
            'message': '住所を追加しました',
            'data': {'address': address.to_dict()}
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500
