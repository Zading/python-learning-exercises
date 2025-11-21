# Programa para contar palabras en un archivo de texto
# Pedir al usuario que ingrese la ruta del archivo e texto a  contar.
# Leer el archivo y contar las palabras.
# Mostrar el número de palabras contadas.
# Si el archivo no existe, mostrar un mensaje de error.
# Si el archivo no es un archivo de texto, mostrar un mensaje de error.

archivo = input("Ingrese la ruta del archivo de texto a contar: "  )
try:
    with open(archivo, 'r', encoding='utf-8') as f:
        try:
            texto=f.read()
        except UnicodeDecodeError:
            print("Error al leer el archivo. El archivo no es un archivo de texto.")
            exit(1)
        except:
            print("Error al leer el archivo.")
            exit(1)
except FileNotFoundError:
    print(f"El archivo {archivo} no existe.")
    exit(1)
             
# Separar el contenido en palabras
import re
palabras=re.findall(r'\b\w+\b', texto.lower())

# Contar las palabras
contador_palabras=len(palabras)
print(f"El archivo {archivo} tiene {contador_palabras} palabras.")

