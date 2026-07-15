import unicodedata

def quitarTildes(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')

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
    "sabado": {
        "spinning": ["Carlos", "Ana", "Luis"],
        "pilates":  ["Carlos", "Ana", "Luis"],
    },
}

# 1. Total de reservas por actividad
reservasPorActividad = {}
for dia, actividades in gimnasio.items():
    for actividad, reservas in actividades.items():
        if actividad in reservasPorActividad:
            reservasPorActividad[actividad] += len(reservas)
        else:
            reservasPorActividad[actividad] = len(reservas)
            
print("Total de reservas por actividad:")
for actividad, total in reservasPorActividad.items():
    print(f"{actividad}: {total} reservas")

# 2. Día con más reservas totales
diasConMasReservas = {}
for dia, actividades in gimnasio.items():
    diasConMasReservas[dia] = sum(len(reservas) for reservas in actividades.values())
    
print("\nReservas totales por días:")
for dia, total in sorted(diasConMasReservas.items(), key=lambda x: x[1], reverse=True):
    print(f"{dia}: {total} reservas")
#Con esto obtengo la cantidad máxima de reservas en un día   
maximo = max(diasConMasReservas.values())
ganadores = [dia for dia, total in diasConMasReservas.items() if total == maximo]
fraseGanadores = ""
if len(ganadores) == 1:
    fraseGanadores = ganadores[0]
else:
    fraseGanadores = ", ".join(ganadores[:-1]) + " y " + ganadores[-1]
    
print(f"\nDia(s) con más reservas totales: {fraseGanadores} con {maximo} reservas.")  
  

# 3. Socio más activo
socioMasActivo = {}
for dia, actividades in gimnasio.items():
    for actividad, reservas in actividades.items():
        for socio in reservas:
            if socio in socioMasActivo:
                socioMasActivo[socio] +=1;
            else:
                socioMasActivo[socio] = 1

maximoSocio = max(socioMasActivo.values())
ganadoresSocio = [socio for socio, total in socioMasActivo.items() if total == maximoSocio]
fraseGanadoresSocio = ""
if len(ganadoresSocio) == 1:
    fraseGanadoresSocio = ganadoresSocio[0]
else:
    fraseGanadoresSocio = ", ".join(ganadoresSocio[:-1]) + " y " + ganadoresSocio[-1]
print(f"\nSocio(s) más activo(s): {fraseGanadoresSocio} con {maximoSocio} reservas.")


# 4. Buscar una actividad
while True:
    actividadBuscada = input("\nIngrese el nombre de la actividad que estas buscando: ").casefold()
    actividadBuscadaFiltro = quitarTildes(actividadBuscada)
    if actividadBuscadaFiltro in reservasPorActividad:
        print(f"La actividad {actividadBuscada} tiene un total de {reservasPorActividad[actividadBuscadaFiltro]} clases reservadas.")
        break
    else:
        print(f"La actividad {actividadBuscada} no se encuentra en el gimnasio. Por favor, ingrese una actividad existente, gracias.")
        

# 5. Ranking de socios
numeroSocios = 1
for socio, total in sorted(socioMasActivo.items(), key=lambda x: x[1], reverse=True):
    estado = "Asiduo" if total > 3 else "Ocasional"
    print(f"{numeroSocios}º Socio: {socio} - {total} reservas - {estado}")
    numeroSocios += 1
    #Simplificaciones posibles (no son errores, pero son más "pythonicas")

El patrón de "si está en el diccionario suma, si no está lo crea" (líneas 29-32 y 63-66) se repite dos veces. Podrías simplificarlo con diccionario[clave] = diccionario.get(clave, 0) + 1 o usando collections.defaultdict(int).
En el punto 5 (ranking), usas un contador manual numeroSocios que incrementas a mano. Podrías reemplazarlo con enumerate(sorted(...), start=1), que es más limpio y evita mantener una variable extra.
Posible hueco funcional a revisar

En el punto 4 (buscar actividad), el while True no tiene forma de salir si el usuario no encuentra la actividad que busca (solo sale cuando acierta). Si el ejercicio pedía poder cancelar la búsqueda, te falta una opción de salida (por ejemplo, escribir "salir").
La función quitarTildes la aplicas solo al texto que escribe el usuario, comparándolo contra las claves originales de reservasPorActividad (que no tienen tildes). Funciona porque ninguna actividad actual lleva tilde, pero si mañana agregas una actividad con tilde en la clave (ej. "spinning" → "ciclismo indoor"), la comparación podría fallar porque solo estás "limpiando" un lado. Vale la pena tenerlo en mente.
Nada de esto es grave — el código corre y resuelve bien los 5 puntos. Son sobre todo cuestiones de limpieza y robustez.