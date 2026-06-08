# #Conversion implicita
# num1 = 20
# num2 = 30.5

# num1 = num1 + num2

# print(type(num1))
# print(type(num2))


# #Conversiones expliciatas
# num3 = 5.8
# print(num3)
# print(type(num3))

# num4 = int(num3)
# print(num4)
# print(type(num4))


#Ejercicio con conversiones implicitas
while True:
    edad = input("INGRESA TU EDAD:")
    try:
        edad = int(edad)
        break
    except ValueError:
        print("Por favor, ingresa un número válido.")

nueva_edad = edad + 1
print(("Tu edad el proximo año será: " + str(nueva_edad)))


# #También se puede manejar el error comprobando si es un número antes de convertirlo
# edad = input("Ingrese su edad:")
# if edad.isdigit():
#     edad = int(edad)
#     nueva_edad = edad + 1
#     print("Tu edad el próximo año será:" + str(nueva_edad))
# else:
#     print("Por favor, introduzca un número entero para determinar su edad")
    