# API REST de Gestión de Inventario

API REST desarrollada con Flask para gestionar transacciones de inventario y calcular ganancias por producto.

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:
```bash
python run.py
```

La API estará disponible en `http://localhost:5000`

## Documentación Swagger

La documentación interactiva de la API está disponible en:
- **Swagger UI**: `http://localhost:5000/docs/`

## Endpoints

### POST /calculate-stock

Procesa transacciones de inventario y calcula el stock actual.

**Cuerpo de la petición:**
```json
{
    "id": "5fef77fc-9056-452c-a247-82fafe19504f",
    "transactionType": "BUY",
    "transactionDate": "2024-01-15",
    "productType": "Laptop",
    "quantity": 10,
    "unitValue": 1000
}
```

**Respuesta exitosa (200):**
```json
{
    "message": "Transacción procesada exitosamente",
    "currentStock": {
        "Laptop": 10
    }
}
```

### GET /product-profit/:product-name

Calcula las ganancias de un producto específico o encuentra el más rentable.

**Para producto específico:**
- `GET /product-profit/Laptop`

**Para el más rentable:**
- `GET /product-profit/all`

**Respuesta exitosa (200):**
```json
{
    "mostProfitableProduct": "Laptop",
    "totalProfit": 3600,
    "allProfits": {
        "Laptop": 3600,
        "Mouse": 600
    }
}
```

## Pruebas

Ejecutar tests unitarios:
```bash
pytest
```

Ejecutar tests con cobertura:
```bash
pytest --cov=app
```

Ejecutar test específico:
```bash
pytest tests/test_api.py::TestInventoryAPI::test_add_transaction_success
```