from flask import Flask
from .extensions import db, migrate
from .routes.order_routes import order_bp
import os

def create_app():
    app = Flask(__name__)

    # Configurações
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL", "sqlite:///orders.db")
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializa extensões
    db.init_app(app)
    migrate.init_app(app, db)

    # Registra blueprint
    app.register_blueprint(order_bp)

    return app
