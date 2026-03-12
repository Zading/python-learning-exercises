# Crear una lista con los cuadrados de los primeros n numeros naturales, solicitar el valor de n al usuario 
# Usar un bucle for para calcular los cuadrados
n = int(input("Ingrese el valor de n: "))
cuadrados = []
for i in range(1, n+1):
    cuadrados.append(i**2)
print(cuadrados)




