# -*- coding: utf-8 -*-
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import sys
import os

# Configurar codificación UTF-8 para la salida en Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def leer_csv(archivo):
    """
    Lee un archivo CSV y retorna un DataFrame de pandas.
    """
    try:
        df = pd.read_csv(archivo)
        print(f"[OK] Archivo '{archivo}' leido correctamente")
        print(f"  Dimensiones: {df.shape[0]} filas x {df.shape[1]} columnas\n")
        return df
    except FileNotFoundError:
        print(f"[ERROR] No se encontro el archivo '{archivo}'")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] Error al leer el archivo: {e}")
        sys.exit(1)

def calcular_estadisticas(df):
    """
    Calcula estadísticas básicas (media, mediana, desviación estándar) 
    para cada columna numérica del DataFrame.
    """
    print("=" * 60)
    print("ESTADÍSTICAS BÁSICAS POR COLUMNA")
    print("=" * 60)
    
    # Seleccionar solo columnas numéricas
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if not columnas_numericas:
        print("[ADVERTENCIA] No se encontraron columnas numericas en el archivo.")
        return None
    
    # Crear un DataFrame con las estadísticas
    estadisticas = pd.DataFrame({
        'Media': df[columnas_numericas].mean(),
        'Mediana': df[columnas_numericas].median(),
        'Desviación Estándar': df[columnas_numericas].std(),
        'Mínimo': df[columnas_numericas].min(),
        'Máximo': df[columnas_numericas].max()
    })
    
    # Mostrar las estadísticas
    print(estadisticas.round(2))
    print()
    
    return estadisticas

def grafica_dispersion(df, columna_x, columna_y):
    """
    Genera una gráfica de dispersión de una columna respecto a otra.
    """
    # Verificar que las columnas existan
    if columna_x not in df.columns:
        print(f"[ERROR] La columna '{columna_x}' no existe en el archivo.")
        print(f"  Columnas disponibles: {', '.join(df.columns)}")
        return
    
    if columna_y not in df.columns:
        print(f"[ERROR] La columna '{columna_y}' no existe en el archivo.")
        print(f"  Columnas disponibles: {', '.join(df.columns)}")
        return
    
    # Verificar que las columnas sean numéricas
    if not pd.api.types.is_numeric_dtype(df[columna_x]):
        print(f"[ERROR] La columna '{columna_x}' no es numerica.")
        return
    
    if not pd.api.types.is_numeric_dtype(df[columna_y]):
        print(f"[ERROR] La columna '{columna_y}' no es numerica.")
        return
    
    # Crear la gráfica
    plt.figure(figsize=(10, 6))
    plt.scatter(df[columna_x], df[columna_y], alpha=0.6, s=50)
    plt.xlabel(columna_x, fontsize=12)
    plt.ylabel(columna_y, fontsize=12)
    plt.title(f'Gráfica de Dispersión: {columna_y} vs {columna_x}', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    
    # Calcular y mostrar el coeficiente de correlación
    correlacion = df[columna_x].corr(df[columna_y])
    plt.text(0.05, 0.95, f'Correlación: {correlacion:.3f}', 
             transform=plt.gca().transAxes, 
             fontsize=11, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    # Guardar la gráfica
    nombre_archivo = f'dispersion_{columna_x}_vs_{columna_y}.png'
    plt.savefig(nombre_archivo, dpi=300, bbox_inches='tight')
    print(f"[OK] Grafica guardada como: {nombre_archivo}")
    
    # Mostrar la gráfica
    plt.show()

def main():
    """
    Función principal del script.
    """
    print("=" * 60)
    print("ANÁLISIS ESTADÍSTICO DE ARCHIVO CSV")
    print("=" * 60)
    print()
    
    # Solicitar el nombre del archivo CSV
    if len(sys.argv) > 1:
        archivo_csv = sys.argv[1]
    else:
        archivo_csv = input("Ingrese el nombre del archivo CSV: ").strip()
    
    # Verificar que el archivo existe
    if not os.path.exists(archivo_csv):
        print(f"[ERROR] El archivo '{archivo_csv}' no existe.")
        sys.exit(1)
    
    # Leer el archivo CSV
    df = leer_csv(archivo_csv)
    
    # Mostrar información básica del DataFrame
    print("Columnas en el archivo:")
    for i, col in enumerate(df.columns, 1):
        tipo = df[col].dtype
        print(f"  {i}. {col} ({tipo})")
    print()
    
    # Calcular estadísticas
    estadisticas = calcular_estadisticas(df)
    
    # Solicitar columnas para la gráfica de dispersión
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if len(columnas_numericas) >= 2:
        print("=" * 60)
        print("GRÁFICA DE DISPERSIÓN")
        print("=" * 60)
        
        if len(sys.argv) > 3:
            columna_x = sys.argv[2]
            columna_y = sys.argv[3]
        else:
            print(f"\nColumnas numéricas disponibles: {', '.join(columnas_numericas)}")
            columna_x = input(f"Ingrese el nombre de la columna para el eje X (o Enter para '{columnas_numericas[0]}'): ").strip()
            if not columna_x:
                columna_x = columnas_numericas[0]
            
            columna_y = input(f"Ingrese el nombre de la columna para el eje Y (o Enter para '{columnas_numericas[1]}'): ").strip()
            if not columna_y:
                columna_y = columnas_numericas[1]
        
        grafica_dispersion(df, columna_x, columna_y)
    else:
        print("[ADVERTENCIA] Se necesitan al menos 2 columnas numericas para generar la grafica de dispersion.")

if __name__ == "__main__":
    main()

