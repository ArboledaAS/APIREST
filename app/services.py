# Almacenamiento en memoria para las transacciones
transactions = []

class InventoryService:
    @staticmethod
    def add_transaction(data):
        """Agrega una nueva transacción al inventario"""
        transactions.append(data)
        return data['id']
    
    @staticmethod
    def calculate_stock():
        """Calcula el stock actual de todos los productos"""
        stock = {}
        for transaction in transactions:
            product = transaction['productType']
            quantity = transaction['quantity']
            
            if product not in stock:
                stock[product] = 0
            
            if transaction['transactionType'] == 'BUY':
                stock[product] += quantity
            else:  # SELL
                stock[product] -= quantity
        
        return stock
    
    @staticmethod
    def calculate_profits():
        """Calcula las ganancias por producto"""
        profits = {}
        
        for transaction in transactions:
            if transaction['transactionType'] == 'SELL':
                product = transaction['productType']
                profit = transaction['quantity'] * transaction['unitValue']
                
                if product not in profits:
                    profits[product] = 0
                profits[product] += profit
        
        return profits
    
    @staticmethod
    def validate_transaction(data):
        """Valida los datos de una transacción"""
        required_fields = ['id', 'transactionType', 'transactionDate', 'productType', 'quantity', 'unitValue']
        
        if not all(field in data for field in required_fields):
            return False, 'Faltan campos requeridos'
        
        if data['transactionType'] not in ['BUY', 'SELL']:
            return False, 'transactionType debe ser BUY o SELL'
        
        if not isinstance(data['quantity'], (int, float)) or data['quantity'] <= 0:
            return False, 'quantity debe ser un número positivo'
        
        if not isinstance(data['unitValue'], (int, float)) or data['unitValue'] <= 0:
            return False, 'unitValue debe ser un número positivo'
        
        return True, None