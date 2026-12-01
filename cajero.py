# desafio_cajero.py
# Simulador de cajero automático con control de saldo y menú interactivo.

saldo = 100000.0
opcion = 0

while opcion != 4:
    print("\n==============================")
    print("      CAJERO AUTOMÁTICO       ")
    print("==============================")
    print("1. Ver saldo")
    print("2. Depositar")
    print("3. Extraer")
    print("4. Salir")
    print("==============================")
    
    opcion = int(input("Seleccione una opción (1-4): "))
    
    if opcion == 1:
        print(f"\nSu saldo actual es: ${saldo:,.2f}")
        
    elif opcion == 2:
        deposito = float(input("Ingrese el monto a depositar: $"))
        if deposito > 0:
            saldo += deposito
            print(f"Depósito exitoso. Nuevo saldo: ${saldo:,.2f}")
        else:
            print("Error: El monto a depositar debe ser mayor a cero.")
            
    elif opcion == 3:
        extraccion = float(input("Ingrese el monto a extraer: $"))
        if extraccion <= 0:
            print("Error: El monto a extraer debe ser mayor a cero.")
        elif extraccion > saldo:
            print(f"Operación denegada: Saldo insuficiente. Su saldo disponible es ${saldo:,.2f}")
        else:
            saldo -= extraccion
            print(f"Extracción exitosa. Nuevo saldo: ${saldo:,.2f}")
            
    elif opcion == 4:
        print("\nGracias por utilizar el cajero automático. ¡Hasta luego!")
        
    else:
        print("\nOpción inválida. Por favor, elija una opción entre 1 y 4.")