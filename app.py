import os
from flask import Flask
from flask_cors import CORS
from database import init_db, seed_data
from routes.auth_routes import auth_bp
from routes.product_routes import product_bp
from routes.order_routes import order_bp
from routes.user_routes import user_bp
from routes.notification_routes import notification_bp
from routes.admin_routes import admin_bp

app = Flask(__name__)
CORS(app, supports_credentials=True, origins=os.environ.get('FRONTEND_URL', 'http://localhost:5173'))
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-me')

app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(product_bp, url_prefix='/api/products')
app.register_blueprint(order_bp, url_prefix='/api/orders')
app.register_blueprint(user_bp, url_prefix='/api/users')
app.register_blueprint(notification_bp, url_prefix='/api/notifications')
app.register_blueprint(admin_bp, url_prefix='/api/admin')

init_db()
seed_data()

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    app.run(debug=debug_mode, port=int(os.environ.get('PORT', 5000)))
