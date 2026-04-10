from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import CartItem, Product, User

cart_bp = Blueprint('cart', __name__, url_prefix='/api/cart')

@cart_bp.route('', methods=['GET'])
@jwt_required()
def get_cart():
    """カート取得"""
    user_id = get_jwt_identity()
    cart_items = CartItem.query.filter_by(user_id=user_id).all()
    
    total_price = 0
    items_data = []
    for item in cart_items:
        item_dict = item.to_dict()
        subtotal = float(item.product.price) * item.quantity
        item_dict['subtotal'] = subtotal
        items_data.append(item_dict)
        total_price += subtotal
    
    return jsonify({
        'success': True,
        'data': {
            'items': items_data,
            'total_price': total_price,
            'item_count': len(items_data)
        }
    }), 200

@cart_bp.route('/items', methods=['POST'])
@jwt_required()
def add_to_cart():
    """カート追加"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if not data or not data.get('product_id') or not data.get('quantity'):
        return jsonify({'success': False, 'error': '商品IDと数量は必須です'}), 400
    
    product = Product.query.get(data['product_id'])
    if not product:
        return jsonify({'success': False, 'error': '商品が見つかりません'}), 404
    
    if data['quantity'] > product.stock:
        return jsonify({'success': False, 'error': '在庫不足です'}), 400
    
    cart_item = CartItem.query.filter_by(
        user_id=user_id,
        product_id=data['product_id']
    ).first()
    
    if cart_item:
        # 既に存在する場合は数量を更新
        new_quantity = cart_item.quantity + data['quantity']
        if new_quantity > product.stock:
            return jsonify({'success': False, 'error': '在庫不足です'}), 400
        cart_item.quantity = new_quantity
    else:
        # 新規作成
        cart_item = CartItem(
            user_id=user_id,
            product_id=data['product_id'],
            quantity=data['quantity']
        )
        db.session.add(cart_item)
    
    try:
        db.session.commit()
        return jsonify({
            'success': True,
            'message': 'カートに追加しました',
            'data': {'cart_item': cart_item.to_dict()}
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@cart_bp.route('/items/<int:item_id>', methods=['PUT'])
@jwt_required()
def update_cart_item(item_id):
    """カート商品更新"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    cart_item = CartItem.query.filter_by(id=item_id, user_id=user_id).first()
    if not cart_item:
        return jsonify({'success': False, 'error': 'カート商品が見つかりません'}), 404
    
    if 'quantity' in data:
        if data['quantity'] <= 0:
            return jsonify({'success': False, 'error': '数量は1以上である必要があります'}), 400
        if data['quantity'] > cart_item.product.stock:
            return jsonify({'success': False, 'error': '在庫不足です'}), 400
        cart_item.quantity = data['quantity']
    
    try:
        db.session.commit()
        return jsonify({
            'success': True,
            'message': 'カートを更新しました',
            'data': {'cart_item': cart_item.to_dict()}
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@cart_bp.route('/items/<int:item_id>', methods=['DELETE'])
@jwt_required()
def delete_cart_item(item_id):
    """カート商品削除"""
    user_id = get_jwt_identity()
    cart_item = CartItem.query.filter_by(id=item_id, user_id=user_id).first()
    
    if not cart_item:
        return jsonify({'success': False, 'error': 'カート商品が見つかりません'}), 404
    
    try:
        db.session.delete(cart_item)
        db.session.commit()
        return jsonify({
            'success': True,
            'message': 'カートから削除しました'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@cart_bp.route('', methods=['DELETE'])
@jwt_required()
def clear_cart():
    """カートをクリア"""
    user_id = get_jwt_identity()
    CartItem.query.filter_by(user_id=user_id).delete()
    
    try:
        db.session.commit()
        return jsonify({
            'success': True,
            'message': 'カートをクリアしました'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500
