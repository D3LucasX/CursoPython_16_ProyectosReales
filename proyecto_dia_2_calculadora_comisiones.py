nombre= input("ingrese su nombre: ")
while True:
    ventas = input("ingrese el total de ventas: ")
    try:
        ventas = float(ventas)
        break
    except ValueError:
        print("Por favor, ingrerese un nmúmero válido para las ventas.")
        
comision = round(ventas * 0.13, 2)
print(f"{nombre}, tu comisión por las ventas realizadas es de : {comision} EUROS")