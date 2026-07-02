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


# 3. Socio más activo


# 4. Buscar una actividad


# 5. Ranking de socios
