# This code prints a greeting message and then prints the numbers from 0 to 4, each on a new line.
print("Hello, Cursor!")
for i in range(5):
    print(i)

# ============================================
# CÓMO ABRIR Y LEER UN ARCHIVO EN PYTHON
# ============================================

# MÉTODO 1: Usando 'with open()' (RECOMENDADO - cierra automáticamente el archivo)
# Leer todo el contenido de una vez
with open('archivo.txt', 'r', encoding='utf-8') as archivo:
    contenido = archivo.read()
    print(contenido)

# MÉTODO 2: Leer línea por línea
with open('archivo.txt', 'r', encoding='utf-8') as archivo:
    for linea in archivo:
        print(linea.strip())  # strip() elimina el salto de línea al final

# MÉTODO 3: Leer todas las líneas en una lista
with open('archivo.txt', 'r', encoding='utf-8') as archivo:
    lineas = archivo.readlines()
    for linea in lineas:
        print(linea.strip())

# MÉTODO 4: Leer solo una línea
with open('archivo.txt', 'r', encoding='utf-8') as archivo:
    primera_linea = archivo.readline()
    print(primera_linea)

# MÉTODO 5: Sin 'with' (debes cerrar manualmente)
archivo = open('archivo.txt', 'r', encoding='utf-8')
contenido = archivo.read()
archivo.close()  # ¡IMPORTANTE! Cerrar el archivo

# NOTAS IMPORTANTES:
# - 'r' = modo lectura (read)
# - 'w' = modo escritura (write - sobrescribe)
# - 'a' = modo añadir (append - agrega al final)
# - encoding='utf-8' es recomendado para archivos de texto
# - 'with open()' es mejor porque cierra el archivo automáticamente