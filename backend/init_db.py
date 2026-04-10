#!/usr/bin/env python
"""初期データ作成スクリプト"""
import os
from app import create_app, db
from app.models import User, Category, Product, Address

def init_database():
    """データベースを初期化"""
    app = create_app(os.getenv('FLASK_ENV', 'development'))
    
    with app.app_context():
        # テーブルを作成
        db.create_all()
        print('テーブルを作成しました')
        
        # テストユーザーを作成
        if not User.query.filter_by(email='test@example.com').first():
            test_user = User(
                email='test@example.com',
                name='テストユーザー',
                phone='090-1234-5678',
                is_admin=False
            )
            test_user.set_password('test')
            db.session.add(test_user)
            db.session.commit()
            print(f'テストユーザーを作成しました: test / test')

        # 管理者ユーザーを作成
        if not User.query.filter_by(email='admin@example.com').first():
            admin_user = User(
                email='admin@example.com',
                name='管理者',
                phone='090-0000-0000',
                is_admin=True
            )
            admin_user.set_password('admin')
            db.session.add(admin_user)
            db.session.commit()
            print(f'管理者ユーザーを作成しました: admin@example.com / admin')
        
        # カテゴリを作成
        if Category.query.count() == 0:
            categories = [
                Category(name='電子機器', description='パソコン、スマートフォンなど', sort_order=1, is_active=True),
                Category(name='衣類', description='衣服、靴など', sort_order=2, is_active=True),
                Category(name='本', description='書籍、雑誌など', sort_order=3, is_active=True),
                Category(name='食品', description='食べ物、飲み物など', sort_order=4, is_active=True),
            ]
            for cat in categories:
                db.session.add(cat)
            db.session.commit()
            print(f'{len(categories)}個のカテゴリを作成しました')
        
        # 商品を作成
        if Product.query.count() == 0:
            products = [
                Product(name='ノートパソコン', description='高性能ノートパソコン', price=150000, category_id=1, stock=50, is_active=True, image_url='https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'),
                Product(name='スマートフォン', description='最新スマートフォン', price=80000, category_id=1, stock=100, is_active=True, image_url='https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=800&q=80'),
                Product(name='ワイヤレスマウス', description='ワイヤレスマウス', price=3000, category_id=1, stock=200, is_active=True, image_url='https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=800&q=80'),
                Product(name='Tシャツ', description='綿100% Tシャツ', price=2000, category_id=2, stock=300, is_active=True, image_url='https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'),
                Product(name='ジーンズ', description='デニムジーンズ', price=8000, category_id=2, stock=150, is_active=True, image_url='https://images.unsplash.com/photo-1580824223275-0f443252440a?auto=format&fit=crop&w=800&q=80'),
                Product(name='Python入門書', description='初心者向けPython教本', price=3500, category_id=3, stock=75, is_active=True, image_url='https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=800&q=80'),
                Product(name='コーヒー豆', description='高級コーヒー豆 100g', price=1500, category_id=4, stock=200, is_active=True, image_url='https://images.unsplash.com/photo-1511920170033-f8396924c348?auto=format&fit=crop&w=800&q=80'),
                Product(name='紅茶セット', description='アッサム紅茶セット', price=2500, category_id=4, stock=100, is_active=True, image_url='https://images.unsplash.com/photo-1517684252015-9294e4dda1c0?auto=format&fit=crop&w=800&q=80'),
            ]
            for product in products:
                db.session.add(product)
            db.session.commit()
            print(f'{len(products)}個の商品を作成しました')

if __name__ == '__main__':
    init_database()
