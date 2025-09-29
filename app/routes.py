from flask import request
from flask_restx import Resource
from app.models import get_models
from app.services import InventoryService

def register_routes(api):
    models = get_models(api)
    
    @api.route('/add-transaction')
    class AddTransaction(Resource):
        @api.expect(models['transaction_model'])
        @api.marshal_with(models['transaction_add_response'])
        @api.doc('add_transaction', description='Agrega una nueva transacción al inventario')
        def post(self):
            data = request.get_json()
            
            # Validar transacción
            is_valid, error_message = InventoryService.validate_transaction(data)
            if not is_valid:
                api.abort(400, error_message)
            
            # Agregar transacción
            transaction_id = InventoryService.add_transaction(data)
            
            return {
                'message': 'Transacción agregada exitosamente',
                'transactionId': transaction_id
            }, 200

    @api.route('/calculate-stock')
    class CalculateStock(Resource):
        @api.marshal_with(models['stock_response'])
        @api.doc('calculate_stock', description='Calcula el stock actual de todos los productos')
        def get(self):
            stock = InventoryService.calculate_stock()
            
            return {
                'message': 'Stock calculado exitosamente',
                'currentStock': stock
            }, 200

    @api.route('/product-profit/<string:product_name>')
    class ProductProfit(Resource):
        @api.doc('get_product_profit', description='Calcula ganancias por producto. Use "all" para el más rentable')
        def get(self, product_name):
            profits = InventoryService.calculate_profits()
            
            # Si se especifica un producto, devolver solo ese
            if product_name != 'all':
                if product_name in profits:
                    return {
                        'productType': product_name,
                        'totalProfit': profits[product_name]
                    }
                else:
                    return {'error': 'Producto no encontrado o sin ventas'}, 404
            
            # Si no hay ganancias
            if not profits:
                return {'error': 'No hay transacciones de venta registradas'}, 404
            
            # Encontrar el producto más rentable
            most_profitable = max(profits.items(), key=lambda x: x[1])
            
            return {
                'mostProfitableProduct': most_profitable[0],
                'totalProfit': most_profitable[1],
                'allProfits': profits
            }