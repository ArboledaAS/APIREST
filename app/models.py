from flask_restx import fields

def get_models(api):
    transaction_model = api.model('Transaction', {
        'id': fields.String(required=True, description='ID de la transacción (UUID)'),
        'transactionType': fields.String(required=True, enum=['BUY', 'SELL'], description='Tipo de transacción'),
        'transactionDate': fields.String(required=True, description='Fecha de la transacción'),
        'productType': fields.String(required=True, description='Tipo de producto'),
        'quantity': fields.Float(required=True, description='Cantidad'),
        'unitValue': fields.Float(required=True, description='Valor unitario')
    })

    stock_response = api.model('StockResponse', {
        'message': fields.String(description='Mensaje de respuesta'),
        'currentStock': fields.Raw(description='Stock actual por producto')
    })

    transaction_add_response = api.model('TransactionAddResponse', {
        'message': fields.String(description='Mensaje de respuesta'),
        'transactionId': fields.String(description='ID de la transacción agregada')
    })

    profit_response = api.model('ProfitResponse', {
        'mostProfitableProduct': fields.String(description='Producto más rentable'),
        'totalProfit': fields.Float(description='Ganancia total'),
        'allProfits': fields.Raw(description='Ganancias por producto')
    })

    return {
        'transaction_model': transaction_model,
        'stock_response': stock_response,
        'transaction_add_response': transaction_add_response,
        'profit_response': profit_response
    }