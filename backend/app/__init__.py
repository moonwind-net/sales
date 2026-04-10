from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS

db = SQLAlchemy()
jwt = JWTManager()

def create_app(config_name='development'):
    """アプリケーションファクトリー"""
    app = Flask(__name__)
    
    # 設定をロード
    from config import config
    app.config.from_object(config[config_name])
    
    # 拡張機能を初期化
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    
    # ブループリントを登録
    from app.routes import auth_bp, products_bp, cart_bp, orders_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(orders_bp)

    # 予期しないエラーをキャッチしてJSONで返す
    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        app.logger.exception(error)
        return jsonify({'success': False, 'error': '内部サーバーエラー', 'details': str(error)}), 500
    
    # データベーステーブルを作成
    with app.app_context():
        db.create_all()
    
    return app
