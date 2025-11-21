# This piece of code checks if a number is prime or not
# A prime number is a number that is divisible only by 1 and itself

def es_primo(n):
    """
    Función que verifica si un número es primo.
    Un número primo es mayor que 1 y solo es divisible por 1 y por sí mismo.
    """
    # Los números menores o iguales a 1 no son primos
    if n <= 1:
        return False
    
    # El 2 es el único número par primo
    if n == 2:
        return True
    
    # Si es par y mayor que 2, no es primo
    if n % 2 == 0:
        return False
    
    # Verificar divisibilidad desde 3 hasta la raíz cuadrada de n (solo números impares)
    # Si encontramos un divisor, no es primo
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    
    # Si no encontramos divisores, es primo
    return True

# Bucle principal del programa
while True:
    # Solicitar al usuario que ingrese un número
    try:
        n = int(input("Ingrese un numero: "))
        
        # Verificar si es primo
        if es_primo(n):
            print(f"{n} es primo")
        else:
            print(f"{n} no es primo")
        
        # Preguntar al usuario si desea continuar
        continuar = input("¿Desea continuar? (s/n): ").lower().strip()
        
        # Si la respuesta no es 's' o 'si', terminar el programa
        if continuar not in ['s', 'si', 'sí', 'y', 'yes']:
            print("Programa terminado.")
            break
            
    except ValueError:
        print("Error: Por favor ingrese un número entero válido.")
    except KeyboardInterrupt:
        print("\nPrograma terminado por el usuario.")
        break
