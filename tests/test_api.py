import pytest
import json

class TestInventoryAPI:
    
    def test_add_transaction_success(self, client, clean_transactions):
        """Test agregar transacción exitosamente"""
        transaction_data = {
            "id": "5fef77fc-9056-452c-a247-82fafe19504f",
            "transactionType": "BUY",
            "transactionDate": "2024-01-15",
            "productType": "Laptop",
            "quantity": 10,
            "unitValue": 1000
        }
        
        response = client.post('/add-transaction', 
                             data=json.dumps(transaction_data),
                             content_type='application/json')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['message'] == 'Transacción agregada exitosamente'
        assert data['transactionId'] == transaction_data['id']

    def test_add_transaction_missing_fields(self, client, clean_transactions):
        """Test agregar transacción con campos faltantes"""
        transaction_data = {
            "id": "5fef77fc-9056-452c-a247-82fafe19504f",
            "transactionType": "BUY"
        }
        
        response = client.post('/add-transaction',
                             data=json.dumps(transaction_data),
                             content_type='application/json')
        
        assert response.status_code == 400

    def test_add_transaction_invalid_type(self, client, clean_transactions):
        """Test agregar transacción con tipo inválido"""
        transaction_data = {
            "id": "5fef77fc-9056-452c-a247-82fafe19504f",
            "transactionType": "INVALID",
            "transactionDate": "2024-01-15",
            "productType": "Laptop",
            "quantity": 10,
            "unitValue": 1000
        }
        
        response = client.post('/add-transaction',
                             data=json.dumps(transaction_data),
                             content_type='application/json')
        
        assert response.status_code == 400

    def test_calculate_stock_empty(self, client, clean_transactions):
        """Test calcular stock sin transacciones"""
        response = client.get('/calculate-stock')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['message'] == 'Stock calculado exitosamente'
        assert data['currentStock'] == {}

    def test_calculate_stock_with_transactions(self, client, clean_transactions):
        """Test calcular stock con transacciones"""
        # Agregar transacciones
        transactions = [
            {
                "id": "1",
                "transactionType": "BUY",
                "transactionDate": "2024-01-15",
                "productType": "Laptop",
                "quantity": 10,
                "unitValue": 1000
            },
            {
                "id": "2",
                "transactionType": "SELL",
                "transactionDate": "2024-01-16",
                "productType": "Laptop",
                "quantity": 3,
                "unitValue": 1200
            }
        ]
        
        for transaction in transactions:
            client.post('/add-transaction',
                       data=json.dumps(transaction),
                       content_type='application/json')
        
        response = client.get('/calculate-stock')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['currentStock']['Laptop'] == 7

    def test_product_profit_not_found(self, client, clean_transactions):
        """Test ganancia de producto no encontrado"""
        response = client.get('/product-profit/NonExistent')
        
        assert response.status_code == 404
        data = response.get_json()
        assert 'error' in data

    def test_product_profit_specific_product(self, client, clean_transactions):
        """Test ganancia de producto específico"""
        # Agregar transacción de venta
        transaction = {
            "id": "1",
            "transactionType": "SELL",
            "transactionDate": "2024-01-15",
            "productType": "Laptop",
            "quantity": 3,
            "unitValue": 1200
        }
        
        client.post('/add-transaction',
                   data=json.dumps(transaction),
                   content_type='application/json')
        
        response = client.get('/product-profit/Laptop')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['productType'] == 'Laptop'
        assert data['totalProfit'] == 3600

    def test_product_profit_most_profitable(self, client, clean_transactions):
        """Test producto más rentable"""
        # Agregar múltiples transacciones de venta
        transactions = [
            {
                "id": "1",
                "transactionType": "SELL",
                "transactionDate": "2024-01-15",
                "productType": "Laptop",
                "quantity": 3,
                "unitValue": 1200
            },
            {
                "id": "2",
                "transactionType": "SELL",
                "transactionDate": "2024-01-16",
                "productType": "Mouse",
                "quantity": 20,
                "unitValue": 30
            }
        ]
        
        for transaction in transactions:
            client.post('/add-transaction',
                       data=json.dumps(transaction),
                       content_type='application/json')
        
        response = client.get('/product-profit/all')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['mostProfitableProduct'] == 'Laptop'
        assert data['totalProfit'] == 3600
        assert 'allProfits' in data