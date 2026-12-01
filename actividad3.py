# actividad_3.py
# Programa que lee números hasta ingresar 0 y calcula cantidad, suma total y promedio.

contador_numeros = 0
acumulador_suma = 0

numero = float(input("Ingrese un número (0 para finalizar): "))

while numero != 0:
    contador_numeros += 1
    acumulador_suma += numero
    numero = float(input("Ingrese otro número (0 para finalizar): "))

print("\n--- Resultados ---")
if contador_numeros > 0:
    promedio = acumulador_suma / contador_numeros
    print(f"Cantidad de números ingresados: {contador_numeros}")
    print(f"Suma total: {acumulador_suma}")
    print(f"Promedio: {promedio:.2f}")
else:
    print("No se ingresaron números distintos de cero.")