# Proyecto día 5 - Análisis de ventas por empleado y mes

## Enunciado

El departamento comercial de una empresa quiere analizar el rendimiento de
sus tres vendedores a lo largo del primer trimestre. Los datos están
organizados en un **diccionario de tres niveles**: el nivel superior tiene
como clave el nombre del empleado, el segundo nivel el mes, y el tercer
nivel una **lista de importes** de cada venta individual realizada ese mes:

```python
ventas = {
    "Carlos": {
        "enero":   [1200, 850, 2300],
        "febrero": [950, 1100],
        "marzo":   [3000, 750, 500, 1200],
    },
    "Laura": {
        "enero":   [2100, 600],
        "febrero": [1800, 2200, 900],
        "marzo":   [1400, 1100],
    },
    "Miguel": {
        "enero":   [500, 300, 700],
        "febrero": [1600, 900],
        "marzo":   [2100, 800, 1300],
    },
}
```

Tu programa debe resolver, en este orden, las siguientes peticiones:

1. **Total anual por empleado**: recorriendo los tres niveles del
   diccionario, calcular y mostrar cuánto ha vendido cada empleado en
   total durante el trimestre (suma de todas sus ventas individuales de
   todos los meses).

2. **Mejor mes de cada empleado**: para cada empleado, determinar en qué
   mes obtuvo el mayor total de ventas y mostrar el mes y el importe.
   Si dos meses empatan, muestra el primero que aparezca.

3. **Venta individual más alta de la empresa**: recorrer todas las listas
   de ventas de todos los empleados y todos los meses para encontrar el
   importe más alto de una sola venta. Mostrar el empleado que la
   realizó, en qué mes fue y el importe.

4. **Total mensual de la empresa**: crear un nuevo diccionario donde la
   clave sea el mes y el valor sea la suma de las ventas de **todos los
   empleados** en ese mes. Mostrar el resultado ordenado por mes
   (enero, febrero, marzo).

5. **Ranking con bonus**: usando los totales del punto 1, calcular la
   media de ventas anuales de la empresa. Mostrar a los empleados
   ordenados de mayor a menor total anual, indicando su posición
   (1º, 2º, 3º) y si obtienen bonus (`[BONUS]`) o no (`[sin bonus]`).
   Un empleado obtiene bonus si su total supera la media de la empresa.

## Pistas

- Para sumar todos los importes de un empleado necesitas dos bucles
  anidados: uno sobre `.values()` de los meses y otro sobre cada lista
  de importes. También puedes aplanarlo con un generador:
  `sum(v for mes in meses.values() for v in mes)`.
- Para encontrar el mes con mayor total de un empleado, primero construye
  un diccionario auxiliar `{mes: sum(lista)}` y luego usa
  `max(aux, key=aux.get)`, igual que hiciste con el producto más vendido.
- Para la venta individual más alta, lleva tres variables auxiliares
  (`venta_max`, `empleado_max`, `mes_max`) y actualízalas cada vez que
  encuentres un `max(lista)` mayor que el actual máximo.
- El total mensual de la empresa se construye acumulando con
  `diccionario.get(mes, 0) + sum(lista)`, igual que acumulaste gastos
  por cliente en el proyecto anterior.
- Para el bonus, calcula la media con
  `sum(total_anual.values()) / len(total_anual)` y compárala con el
  total de cada empleado al recorrer el ranking ordenado.
