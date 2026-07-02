# Proyecto día 6 - Reservas de clases de un gimnasio

## Enunciado

Un gimnasio registra las reservas de sus clases dirigidas a lo largo de la
semana. Los datos están organizados en un **diccionario de tres niveles**:
el nivel superior tiene como clave el día, el segundo nivel el nombre de la
actividad, y el tercer nivel una **lista de nombres de socios** apuntados a
esa clase ese día:

```python
gimnasio = {
    "lunes": {
        "yoga":     ["Ana", "Luis", "Marta"],
        "spinning": ["Carlos", "Ana"],
    },
    "miercoles": {
        "yoga":    ["Luis", "Marta", "Carlos", "Ana"],
        "pilates": ["Marta"],
    },
    "viernes": {
        "spinning": ["Carlos", "Ana", "Luis"],
        "pilates":  ["Marta", "Ana"],
    },
}
```

Tu programa debe resolver, en este orden, las siguientes peticiones:

1. **Total de reservas por actividad**: recorriendo los tres niveles del
   diccionario, calcular cuántas reservas ha tenido cada actividad (yoga,
   spinning, pilates) sumadas entre todos los días de la semana. Muestra el
   resultado como `{"yoga": ..., "spinning": ..., "pilates": ...}`.

2. **Día con más reservas totales**: para cada día, suma las reservas de
   todas sus actividades y determina cuál es el día con más reservas en
   total. Muestra el día y el número de reservas.

3. **Socio más activo**: recorre todas las listas de socios de todos los
   días y actividades para contar cuántas veces aparece cada nombre (cada
   aparición es una reserva). Muestra el socio con más reservas y cuántas
   tiene. Si hay empate, muestra el primero que encuentres.

4. **Buscar una actividad**: pide al usuario el nombre de una actividad por
   teclado y muestra en qué días se imparte y cuántos socios hay apuntados
   cada uno de esos días. Si la actividad no existe en ningún día, avisa al
   usuario en lugar de fallar con un error.

5. **Ranking de socios**: usando los conteos del punto 3, muestra a todos
   los socios ordenados de mayor a menor número de reservas totales,
   indicando su posición (1º, 2º, 3º...) y marcando con `[ASIDUO]` a
   quienes tengan 3 o más reservas en la semana, o `[ocasional]` en caso
   contrario.

## Pistas

- Para contar reservas por actividad necesitas recorrer `.values()` de los
  días y luego, dentro, `.items()` de las actividades, acumulando con
  `diccionario.get(actividad, 0) + len(lista_de_socios)`.
- Para el día con más reservas, construye primero un diccionario auxiliar
  `{dia: total_reservas}` sumando `len(lista)` de todas las actividades de
  ese día, y luego usa `max(aux, key=aux.get)`.
- Para contar cuántas veces aparece cada socio, recorre todas las listas de
  nombres y ve acumulando en un diccionario con
  `contador[nombre] = contador.get(nombre, 0) + 1` por cada nombre que
  encuentres.
- En el punto 4, recuerda que el nombre de la actividad puede escribirse
  con distinta mayúscula/minúscula que en el diccionario: compara siempre
  en minúsculas con `.lower()`. Usa un `bool` (por ejemplo `encontrada`)
  para saber si la actividad apareció en algún día y así poder avisar si
  no existe.
- Para el ranking, ordena con
  `sorted(contador.items(), key=lambda item: item[1], reverse=True)` y
  numera con `enumerate(..., start=1)`, igual que hiciste con el ranking
  de bonus del proyecto anterior.
