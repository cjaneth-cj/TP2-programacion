# actividad_5.py
# Programa que genera todas las tablas de multiplicar del 1 al 10.

for tabla in range(1, 11):
    print(f"\n=== TABLA DEL {tabla} ===")
    for multiplicador in range(1, 11):
        resultado = tabla * multiplicador
        print(f"{tabla} x {multiplicador} = {resultado}")