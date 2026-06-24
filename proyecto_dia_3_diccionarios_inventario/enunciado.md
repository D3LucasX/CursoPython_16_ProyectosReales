# Proyecto día 3 - Gestión de inventario con diccionarios

## Enunciado

Una pequeña tienda quiere digitalizar el control de su inventario usando un
diccionario de Python. Tienes que programar un script que parta del
siguiente diccionario de inventario inicial (clave = nombre del producto,
valor = otro diccionario con `precio` y `stock`):

```python
inventario = {
    "manzana": {"precio": 0.50, "stock": 100},
    "pan": {"precio": 1.20, "stock": 50},
    "leche": {"precio": 0.95, "stock": 30},
    "huevos": {"precio": 2.10, "stock": 20},
    "arroz": {"precio": 1.75, "stock": 80},
}
```

Tu programa debe resolver, en este orden, las siguientes peticiones:

1. **Consultar un producto**: pedir al usuario el nombre de un producto por
   teclado y mostrar su precio y su stock. Si el producto no existe en el
   diccionario, debe avisar de ello sin que el programa se rompa.

2. **Recorrer el inventario completo**: mostrar por pantalla, uno por uno,
   todos los productos con su precio y su stock (por ejemplo:
   `"manzana -> precio: 0.50 EUR, stock: 100 unidades"`).

3. **Calcular el valor total del inventario**: recorriendo el diccionario,
   calcular y mostrar la suma de `precio * stock` de todos los productos.

4. **Crear un nuevo diccionario filtrado**: a partir del inventario
   original, crear un nuevo diccionario que contenga únicamente los
   productos cuyo stock sea menor a 40 unidades (productos que habría que
   reponer). Mostrar ese nuevo diccionario por pantalla.

5. **Actualizar el inventario**: pedir al usuario un producto y una
   cantidad vendida, y restar esa cantidad al stock del producto
   correspondiente dentro del diccionario original. Si el producto no
   existe, o la cantidad vendida es mayor que el stock disponible, debe
   mostrarse un mensaje de error adecuado.

## Pistas

- Usa `diccionario.get(clave)` para consultar sin que salte un error si la
  clave no existe.
- Para recorrer un diccionario y acceder a clave y valor a la vez, usa
  `for clave, valor in diccionario.items():`.
- El nuevo diccionario filtrado se puede construir con un bucle `for` y un
  `if`, o con una comprensión de diccionario (dict comprehension).
- Valida siempre las entradas numéricas del usuario con `try/except`, como
  ya hiciste en el ejercicio de la calculadora de comisiones.
