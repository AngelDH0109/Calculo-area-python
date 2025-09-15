import math

#    · Paso 1: Solicitar al usuaio que ingrese el radio del círculo.

radio = float(input("Por favor, ingrese el radio del cícrulo: "))

#    · Paso 2: Calcular el area del círculo utilizando la fórmula area = pi * radio cuadrado.

area = math.pi * (radio**2)

#    · Paso 3: Mostrar al usuario el área calculada.

print("El área con radio ", radio, "del cìrculo es: ", area)
