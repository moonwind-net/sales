#!/usr/bin/env python
import os
from app import create_app, db
from app.models import User, Category, Product, Address

app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    with app.app_context():
        # テストデータを既に作成しているかチェック
        user = User.query.filter_by(email='test@example.com').first()
        
        if not user:
            print('初期データを作成しています...')
            
            # テストユーザーを作成
            test_user = User(
                email='test@example.com',
                name='テストユーザー',
                phone='090-1234-5678'
            )
            test_user.set_password('test')
            db.session.add(test_user)
            db.session.commit()
            
            # カテゴリを作成
            categories = [
                Category(name='電子機器', description='パソコン、スマートフォンなど', sort_order=1, is_active=True),
                Category(name='衣類', description='衣服、靴など', sort_order=2, is_active=True),
                Category(name='本', description='書籍、雑誌など', sort_order=3, is_active=True),
                Category(name='食品', description='食べ物、飲み物など', sort_order=4, is_active=True),
            ]
            for cat in categories:
                db.session.add(cat)
            db.session.commit()
            
            # 商品を作成
            products = [
                Product(name='ノートパソコン', description='高性能ノートパソコン', price=150000, category_id=1, stock=50, is_active=True, image_url='https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'),
                Product(name='スマートフォン', description='最新スマートフォン', price=80000, category_id=1, stock=100, is_active=True, image_url='https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=800&q=80'),
                Product(name='ワイヤレスマウス', description='ワイヤレスマウス', price=3000, category_id=1, stock=200, is_active=True, image_url='https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'),
                Product(name='Tシャツ', description='綿100% Tシャツ', price=2000, category_id=2, stock=300, is_active=True, image_url='https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'),
                Product(name='ジーンズ', description='デニムジーンズ', price=8000, category_id=2, stock=150, is_active=True, image_url='https://images.unsplash.com/photo-1580824223275-0f443252440a?auto=format&fit=crop&w=800&q=80'),
                Product(name='Python入門書', description='初心者向けPython教本', price=3500, category_id=3, stock=75, is_active=True, image_url='https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=800&q=80'),
                Product(name='コーヒー豆', description='高級コーヒー豆 100g', price=1500, category_id=4, stock=200, is_active=True, image_url='https://images.unsplash.com/photo-1511920170033-f8396924c348?auto=format&fit=crop&w=800&q=80'),
                Product(name='紅茶セット', description='アッサム紅茶セット', price=2500, category_id=4, stock=100, is_active=True, image_url='https://images.unsplash.com/photo-1517684252015-9294e4dda1c0?auto=format&fit=crop&w=800&q=80'),
            ]
            for product in products:
                db.session.add(product)
            db.session.commit()
            
            # デフォルト住所を作成
            address = Address(
                user_id=test_user.id,
                postal_code='100-0001',
                prefecture='東京都',
                city='千代田区',
                address_line1='丸の内1-1-1',
                address_line2='テストビル 10階',
                phone='090-1234-5678',
                is_default=True
            )
            db.session.add(address)
            db.session.commit()
            
            print('初期データを作成しました！')
            print('テストユーザー: test@example.com / test')
    
    app.run(host='0.0.0.0', port=5000, debug=True)
