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
        #Con esto me ahorro el if else, porque lo que hace es que si la actividad
        #no existe, lo crea con valor 0 y le suma la cantidad de resservas
        #porque len(reservas) me da la cantidad de reservas de esa actividad
        #y si ya existe, le suma la cantidad de reservas que ya tiene.
        reservasPorActividad[actividad] = reservasPorActividad.get(actividad,0) + len(reservas)
            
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
            #aqui pasa lo mismo que en el punto 1, si el socio no existe, lo crea con
            #valor 0, y le suma 1, si ya existe, le suma uno al valor actual.
            socioMasActivo[socio] = socioMasActivo.get(socio, 0) + 1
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