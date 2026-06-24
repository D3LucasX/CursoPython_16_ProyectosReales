from unittest import case


inventario = {
    "manzana": {"precio": 0.50, "stock": 100},
    "pan": {"precio": 1.20, "stock": 50},
    "leche": {"precio": 0.95, "stock": 30},
    "huevos": {"precio": 2.10, "stock": 20},
    "arroz": {"precio": 1.75, "stock": 80},
}
while True:
    switch = input("Ingrese la opción que desea realizar: \n"
                "1. Consultar un producto \n"
                "2. Recorrer el inventario completo \n"
                "3. Calcular el valor total del inventario \n"
                "4. crear un nuevo diccionario filtrando con stock menor a 40 \n"
                "5. Actualizar el inventario tras una venta \n"
                "6. salir\n")
    try:
        switch = int(switch)
        break
    except ValueError:
        print("Por favor, ingrese un número válido para la opción")
        continue        


match switch:
        
    case 1:
        # # 1. Consultar un producto
        producto = input("Ingrese el nombre del producto que desea buscar: ")
        if producto in inventario:
            print(f"El producto {producto} está disponible. Precio: {inventario[producto]['precio']}")
        else:
            print(f"El producto {producto} No estça disponible.")
    
    case 2:
        # 2. Recorrer el inventario completo
        for producto, detalles in inventario.items():
            print(f"Producto: {producto}, Precio: {detalles['precio']}, stock: {detalles['stock']}")
            
    case 3:
        # 3. Calcular el valor total del inventario
        total_inventario = 0;
        for producto, detalles in inventario.items():
            total_inventario += detalles['precio'] * detalles['stock']
        print(f"El valor total del inventario es: {total_inventario}")
    
    case 4:
        # 4. Crear un nuevo diccionario filtrado (stock < 40)
        inventario_bajo_stock = {}
        for producto, detalles in inventario.items():
            if detalles['stock'] < 40:
                inventario_bajo_stock[producto] = detalles
        print("Productos con stock menor a 40")
        for producto, detalles in inventario_bajo_stock.items():
            print(f"Producto: {producto}, Precio: {detalles['precio']}, stock: {detalles['stock']}")
    
    case 5:
        # 5. Actualizar el inventario tras una venta
        producto_vendido = input("Ingrese el nombre del produto que desea comprar");
        if producto_vendido in inventario:
            while True:
                cantidad_vendida = input(f"Ingrese la cantidad de {producto_vendido} que desea comprar: ")
                try:
                    cantidad_vendida = int(cantidad_vendida)
                    break
                except ValueError:
                    print("Por favor, ingrese un número válido para la cantidad.")
                    
            if cantidad_vendida <= inventario[producto_vendido]['stock']:
                inventario[producto_vendido]['stock'] -= cantidad_vendida;
                print(f"compra realizada con éxito. Stock restante de {producto_vendido} es {inventario[producto_vendido]['stock']}")
            else:
                print(f"No hay suficiente stock de {producto_vendido}")
        else:
            print(f"El producto {producto_vendido} no está disponibleen el inventario.")
    case 6:
        print("saliendo del programa...")
    case _:
        print('Opción inválida. Por favor, ingrese un número válido entre el 1 y el 6.') 