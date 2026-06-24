# Proyecto día 4 - Análisis de pedidos de una tienda online

## Enunciado

Una tienda online ha exportado sus pedidos del último mes en la siguiente
estructura: una **lista de diccionarios**, donde cada pedido tiene un
cliente y una lista de productos comprados (cada producto, a su vez, es un
diccionario):

```python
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
```

Tu programa debe resolver, en este orden, las siguientes peticiones:

1. **Gasto total por cliente**: recorriendo `pedidos`, crear un diccionario
   donde la clave sea el nombre del cliente y el valor sea la suma de
   `precio * cantidad` de todos los productos de todos sus pedidos (un
   mismo cliente puede aparecer en varios pedidos, como Ana). Resultado
   esperado de ejemplo: `{"Ana": ..., "Luis": ..., "Marta": ...}`.

2. **Producto más vendido**: calcular qué producto (por nombre) ha vendido
   más **unidades en total** sumando la cantidad a través de todos los
   pedidos y todos los clientes, y mostrar su nombre y el total de
   unidades vendidas.

3. **Catálogo de compras por cliente**: crear un diccionario donde la
   clave sea el cliente y el valor sea una **lista sin duplicados** de los
   nombres de los productos que ha comprado (aunque los haya comprado en
   pedidos distintos).

4. **Filtrar pedidos por importe**: pedir al usuario un importe mínimo por
   teclado y mostrar únicamente los pedidos (cliente + lista de productos)
   cuyo importe total sea mayor o igual a ese valor.

5. **Ranking de clientes**: usando el diccionario del punto 1, mostrar a
   los clientes ordenados de mayor a menor gasto total, indicando la
   posición (1º, 2º, 3º...).

## Pistas

- Para acumular en un diccionario sin que salte `KeyError` la primera vez
  que aparece una clave, usa `diccionario[clave] = diccionario.get(clave, 0) + valor`.
- Para evitar duplicados en una lista puedes comprobar `if producto not in lista`
  antes de añadirlo, o construir un `set` y convertirlo a `list` al final.
- Para ordenar un diccionario por su valor, usa
  `sorted(diccionario.items(), key=lambda item: item[1], reverse=True)`.
- Recuerda validar la entrada numérica del punto 4 con `try/except`, como
  ya has hecho en ejercicios anteriores.
