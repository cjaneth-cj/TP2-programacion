# actividad_1.py
# Programa que muestra la tabla de multiplicar de un número ingresado por teclado.

numero = int(input("Ingrese un número entero para ver su tabla de multiplicar: "))

print(f"\n--- Tabla del {numero} ---")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")