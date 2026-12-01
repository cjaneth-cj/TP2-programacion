# actividad_2.py
# Programa que solicita 20 números enteros e informa cuántos son pares y cuántos impares.

vueltas = 1
contador_pares = 0
contador_impares = 0

while vueltas <= 20:
    numero = int(input(f"Ingrese el número entero ({vueltas}/20): "))
    
    if numero % 2 == 0:
        contador_pares += 1
    else:
        contador_impares += 1
        
    vueltas += 1

print("\n--- Resultados ---")
print(f"Cantidad de números pares: {contador_pares}")
print(f"Cantidad de números impares: {contador_impares}")