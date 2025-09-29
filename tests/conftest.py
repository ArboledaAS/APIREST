import pytest
from app import create_app
from app.services import transactions

@pytest.fixture
def app():
    """Crear aplicación para testing"""
    app = create_app('default')
    app.config['TESTING'] = True
    return app

@pytest.fixture
def client(app):
    """Cliente de prueba"""
    return app.test_client()

@pytest.fixture
def clean_transactions():
    """Limpiar transacciones antes de cada test"""
    transactions.clear()
    yield
    transactions.clear()