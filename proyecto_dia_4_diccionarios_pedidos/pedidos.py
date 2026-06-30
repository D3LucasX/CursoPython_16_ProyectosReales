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
    # Creamos un diccionario que alamacene cada cliente con su gasto total
    cliente = pedido["cliente"]
    total_pedido = sum(producto.get("precio", 0) * producto.get("cantidad", 0) for producto in pedido["productos"])
    if cliente in gasto_por_cliente:
        gasto_por_cliente[cliente] += total_pedido
    else:
        gasto_por_cliente[cliente] = total_pedido
        
print("Gasto total por cliente:")
for cliente, gasto in gasto_por_cliente.items():
    print(f"{cliente}: {gasto:.2f} €")
    
# 2. Producto más vendido (en unidades)
diccionario_productos_cantidad ={}
for pedido in pedidos:
    for producto in pedido["productos"]:
        nombre_producto = producto["nombre"]
        cantidad_producto = producto["cantidad"]
        if nombre_producto in diccionario_productos_cantidad:
            diccionario_productos_cantidad[nombre_producto] += cantidad_producto
        else:
            diccionario_productos_cantidad[nombre_producto] = cantidad_producto
print("\nProducto más vendido (En unidades):")
#Con max te saca el valor mas alto de la clave, pero sin key, daría un resultado incorrecto
#porque filtraría por el orden alfabético de las claves, basandose en la primera letra
#de cada clave(Z > A en codigo ascii).
#Con la key, le asignamos en este caso que filtre por el valor de cada clave, que es la cantidad de productos vendidos.
producto_mas_vendido = max(diccionario_productos_cantidad, key=diccionario_productos_cantidad.get)
cantidad_mas_vendida = diccionario_productos_cantidad[producto_mas_vendido]
print(f"{producto_mas_vendido}: {cantidad_mas_vendida} unidades")

# 3. Catálogo de compras por cliente (sin duplicados)
# lista_productos_por_cliente = {}
# for pedido in pedidos:
#     cliente = pedido["cliente"]
#     productos = [producto["nombre"] for producto in pedido["productos"]]
#     if cliente in lista_productos_por_cliente:
#         lista_productos_por_cliente[cliente].update(productos)
#     else:
#         lista_productos_por_cliente[cliente] = set(productos)
        
# print("\nCatálogo de compras por cliente (sin duplicados): ")
# for cliente, productos in lista_productos_por_cliente.items():
#     print(f"{cliente}: {', '.join(productos)}")

lista_productos_por_cliente = {}
for pedido in pedidos:
    cliente = pedido["cliente"]
    productos = [producto["nombre"] for producto in pedido["productos"]]
    
    if cliente in lista_productos_por_cliente:
        # En lugar de .update() de un set, añadimos al diccionario manteniendo el orden
        for prod in productos:
            lista_productos_por_cliente[cliente][prod] = True
    else:
        # Creamos un diccionario vacío para este cliente usando sus productos como claves
        lista_productos_por_cliente[cliente] = dict.fromkeys(productos)
        
print("\nCatálogo de compras por cliente (sin duplicados): ")
for cliente, productos in lista_productos_por_cliente.items():
    print(f"{cliente}: {', '.join(productos.keys())}")
# 4. Filtrar pedidos por importe mínimo (pedido por teclado)
importe_minimo = float(input("\nIngrese el importe mínimo para filtrar pedidos: "))
pedidos_filtrados = []
for pedido in pedidos:
    try:
        productos = pedido.get("productos")
        total_pedido = sum(producto.get("precio" , 0) * producto.get("cantidad" , 0) for producto in pedido["productos"])
    except (TypeError, ValueError):
        print(f"Error al calcular el total del pedido para el cliente {pedido['cliente']}")
        continue

    if total_pedido >= importe_minimo:
        pedidos_filtrados.append((pedido, total_pedido))
    
if not pedidos_filtrados:
    print("No hay pedidos que cumplan con el importe mínimo indicado\n")
else:
    print(f"\nPedidos filtrados por importe mínimo: {importe_minimo:.2f}€" )
    for pedido, total_pedido in pedidos_filtrados:
        print(f"Cliente: {pedido['cliente']} - Total: {total_pedido:.2f}€")
        for producto in pedido['productos']:
            print(f"  Producto: {producto['nombre']}, Precio: {producto['precio']}, Cantidad: {producto['cantidad']}")
        
# 5. Ranking de clientes por gasto total
print("\nRanking de clientes por gasto total:")
ranking = 0;
for cliente, gasto_total in sorted(gasto_por_cliente.items(), key=lambda x: x[1], reverse=True):
    ranking += 1
    print(f"{ranking}º -> {cliente}: {gasto_total:.2f} €")