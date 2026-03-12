# Ejercicio de calculadora simple
# El usuario selecciona la operación que desea realizar

while True:
    print("\n" + "="*50)
    print("Seleccione la operación que desea realizar:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")
    print("="*50)
    
    opcion = input("Ingrese el número de la operación (1/2/3/4/5): ").strip()
    
    # Validar opción antes de pedir números
    if opcion == '5' or opcion.lower() == 'salir':
        print("\nSaliendo de la calculadora. ¡Hasta luego!")
        break
    
    if opcion not in ['1', '2', '3', '4']:
        print("\n❌ Error: Opción no válida. Por favor seleccione una opción del 1 al 5.")
        continue
    
    # Se le solicita al usuario que ingrese dos números 
    try:
        num1 = float(input("\nIngrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
    except ValueError:
        print("\n❌ Error: Por favor, ingrese valores numéricos válidos.")
        continue
    
    # Se ejecuta la operación y se muestra el resultado
    print()  # Línea en blanco para mejor legibilidad
    if opcion == '1':
        resultado = num1 + num2
        print(f"✓ El resultado de la suma es: {resultado}")
    elif opcion == '2':
        resultado = num1 - num2
        print(f"✓ El resultado de la resta es: {resultado}")
    elif opcion == '3':
        resultado = num1 * num2
        print(f"✓ El resultado de la multiplicación es: {resultado}")
    elif opcion == '4':
        if num2 == 0:
            print("❌ Error: No se puede dividir entre cero.")
        else:
            resultado = num1 / num2
            print(f"✓ El resultado de la división es: {resultado}")