import pytest
from app.services import InventoryService, transactions

class TestInventoryService:
    
    def test_validate_transaction_success(self):
        """Test validación exitosa de transacción"""
        data = {
            "id": "test-id",
            "transactionType": "BUY",
            "transactionDate": "2024-01-15",
            "productType": "Laptop",
            "quantity": 10,
            "unitValue": 1000
        }
        
        is_valid, error = InventoryService.validate_transaction(data)
        assert is_valid is True
        assert error is None

    def test_validate_transaction_missing_fields(self):
        """Test validación con campos faltantes"""
        data = {"id": "test-id"}
        
        is_valid, error = InventoryService.validate_transaction(data)
        assert is_valid is False
        assert "Faltan campos requeridos" in error

    def test_validate_transaction_invalid_type(self):
        """Test validación con tipo inválido"""
        data = {
            "id": "test-id",
            "transactionType": "INVALID",
            "transactionDate": "2024-01-15",
            "productType": "Laptop",
            "quantity": 10,
            "unitValue": 1000
        }
        
        is_valid, error = InventoryService.validate_transaction(data)
        assert is_valid is False
        assert "transactionType debe ser BUY o SELL" in error

    def test_add_transaction(self):
        """Test agregar transacción"""
        transactions.clear()
        
        data = {
            "id": "test-id",
            "transactionType": "BUY",
            "transactionDate": "2024-01-15",
            "productType": "Laptop",
            "quantity": 10,
            "unitValue": 1000
        }
        
        transaction_id = InventoryService.add_transaction(data)
        assert transaction_id == "test-id"
        assert len(transactions) == 1

    def test_calculate_stock(self):
        """Test cálculo de stock"""
        transactions.clear()
        
        test_transactions = [
            {
                "id": "1",
                "transactionType": "BUY",
                "productType": "Laptop",
                "quantity": 10,
                "unitValue": 1000
            },
            {
                "id": "2",
                "transactionType": "SELL",
                "productType": "Laptop",
                "quantity": 3,
                "unitValue": 1200
            }
        ]
        
        for transaction in test_transactions:
            InventoryService.add_transaction(transaction)
        
        stock = InventoryService.calculate_stock()
        assert stock['Laptop'] == 7

    def test_calculate_profits(self):
        """Test cálculo de ganancias"""
        transactions.clear()
        
        test_transactions = [
            {
                "id": "1",
                "transactionType": "SELL",
                "productType": "Laptop",
                "quantity": 3,
                "unitValue": 1200
            },
            {
                "id": "2",
                "transactionType": "BUY",
                "productType": "Laptop",
                "quantity": 10,
                "unitValue": 1000
            }
        ]
        
        for transaction in test_transactions:
            InventoryService.add_transaction(transaction)
        
        profits = InventoryService.calculate_profits()
        assert profits['Laptop'] == 3600