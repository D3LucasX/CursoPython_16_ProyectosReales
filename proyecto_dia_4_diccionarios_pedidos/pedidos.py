pedidos = [
    {
        "cliente": "Ana",
        "productos": [
            {"nombre": "manzana", "precio": 0.50, "cantidad": 10},
            {"nombre": "pan", "precio": 1.20, "cantidad": 2},
        ],
    },
    {
        "cliente": "Luis",
        "productos": [
            {"nombre": "leche", "precio": 0.95, "cantidad": 6},
            {"nombre": "huevos", "precio": 2.10, "cantidad": 1},
        ],
    },
    {
        "cliente": "Ana",
        "productos": [
            {"nombre": "arroz", "precio": 1.75, "cantidad": 4},
            {"nombre": "manzana", "precio": 0.50, "cantidad": 5},
        ],
    },
    {
        "cliente": "Marta",
        "productos": [
            {"nombre": "pan", "precio": 1.20, "cantidad": 1},
            {"nombre": "leche", "precio": 0.95, "cantidad": 3},
            {"nombre": "huevos", "precio": 2.10, "cantidad": 2},
        ],
    },
]

# 1. Gasto total por cliente
gasto_por_cliente = {}
for pedido in pedidos:
    cliente = pedido["cliente"]
    total_pedido = sum(producto["precio"] * producto["cantidad"])
    if cliente in gasto_por_cliente:
        gasto_por_cliente[cliente] += total_pedido
    else:
        gasto_por_cliente[cliente] = total_pedido
    
    print(f"Gasto total por clientes: {gasto_por_cliente}")
# 2. Producto más vendido (en unidades)

# 3. Catálogo de compras por cliente (sin duplicados)

# 4. Filtrar pedidos por importe mínimo (pedido por teclado)

# 5. Ranking de clientes por gasto total
