from flask import Flask
from flask_restx import Api
from config import config

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar API
    api = Api(
        app, 
        doc='/docs/', 
        title='API de Gestión de Inventario',
        description='API REST para gestionar transacciones de inventario',
        version='1.0'
    )
    
    # Registrar blueprints/namespaces
    from app.routes import register_routes
    register_routes(api)
    
    return app