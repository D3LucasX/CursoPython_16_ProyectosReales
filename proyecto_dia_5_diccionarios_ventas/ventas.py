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

# 1. Total anual por empleado
totalAnualPorEmpleado = {}
for empleado, meses in ventas.items():
    for mes, ventas_mes in meses.items():
        total_mes = sum(ventas_mes)
        if empleado in totalAnualPorEmpleado:
            totalAnualPorEmpleado[empleado] += total_mes
        else:
            totalAnualPorEmpleado[empleado] = total_mes
            
print("Total anual por empleado:")
for empleado, total in sorted(totalAnualPorEmpleado.items(), key=lambda x: x[1], reverse=True):
    print(f"{empleado}: {total}€")
    
print("\n")
# 2. Mejor mes de cada empleado
#Para explicar lo que hago aqui, 
mejorMesPorEmpleado = {}
for empleado, meses in ventas.items():
    totales_mes = {mes: sum(ventas_mes) for mes, ventas_mes in meses.items()}
    mejor_mes = max(totales_mes, key=totales_mes.get)
    mejorMesPorEmpleado[empleado] = mejor_mes,totales_mes[mejor_mes]
    
for empleado,(mes,total) in mejorMesPorEmpleado.items():
    print(f"Mejor mes de {empleado}: {mes} con {total}€")

# 3. Venta individual más alta de la empresa
vendedorTop = ""
mesTop = ""
cantidadTop = 0
for empleado, meses in ventas.items():
    for mes, ventas_mes in meses.items():
        #esto me da la venta mas alta de cada mes, el importe.
        venta_maxima = max(ventas_mes)
        if venta_maxima > cantidadTop:
            cantidadTop = venta_maxima
            vendedorTop = empleado
            mesTop = mes
            
print(f"\nVenta individual más alta de la empresa: {vendedorTop} con {cantidadTop}€ en el mes de {mesTop}.")


# 4. Total mensual de la empresa
totalPorMes = {}
for empleado, meses in ventas.items():
    for mes, ventas_mes in meses.items():
        total_mes = sum(ventas_mes)
        if mes in totalPorMes:
            totalPorMes[mes] += total_mes
        else:
            totalPorMes[mes] =total_mes
print("\nTotal mensual de la empresa: ")
for mes, total in totalPorMes.items():
    print(f"{mes}: {total}€")

# 5. Ranking con bonus
empleadoConBonus = {}
media_ventas = sum(totalAnualPorEmpleado.values()) / len(totalAnualPorEmpleado)
#Ahora calculamos la media de ventas anuales de la empresa
for empleado, total in sorted(totalAnualPorEmpleado.items(), key=lambda x: x[1], reverse=True):
    if total > media_ventas:
        empleadoConBonus[empleado] = True
    else:
        empleadoConBonus[empleado] = False
print("\nRanking con bonus: ")
print(f"\n(La media es {media_ventas:.2f}€)")
ranking = 1
for empleado, bonus in empleadoConBonus.items():
    print(f"{ranking}º -> {empleado}: {'Con bonus' if bonus else 'Sin bonus'}")
    ranking +=1
    