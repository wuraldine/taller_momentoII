import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv('ventas.csv') # Carga el archivo CSV con los datos de ventas
clientes = pd.read_csv('cliente.csv') # Carga el archivo CSV con los datos de clientes

ventas_reducido = pd.read_csv("ventas.csv" , usecols=['producto', 'total']) # Carga solo las columnas necesarias del archivo CSV de ventas
print(ventas_reducido.head()) # Muestra las primeras filas del DataFrame reducido de ventas

ventas.shape # Muestra la cantidad de filas y columnas del DataFrame de ventas
print(f"El DataFrame de ventas tiene {ventas.shape[0]} filas y {ventas.shape[1]} columnas.") # Imprime la cantidad de filas y columnas del DataFrame de ventas

ventas.info() # Muestra información sobre el DataFrame de ventas, incluyendo tipos de datos y valores nulos
print("Información del DataFrame de ventas:")
ventas.info() # Muestra información sobre el DataFrame de ventas, incluyendo tipos de datos y valores nulos

ventas.describe() # Muestra estadísticas descriptivas del DataFrame de ventas, como media, mediana, etc.
print("Estadísticas descriptivas del DataFrame de ventas:")
ventas.describe() # Muestra estadísticas descriptivas del DataFrame de ventas, como media, mediana, etc.

print("Valores de la columna 'total' del DataFrame de ventas:")
print(ventas.total) # Muestra la columna 'total' del DataFrame de ventas

print("Valores de la columna 'edad' del DataFrame de clientes:")
print(clientes.edad) # Muestra la columna 'edad' del DataFrame de clientes

ventas.index = ventas.id_venta
print("Índices del DataFrame de ventas:")
print(ventas.index) # Muestra los índices del DataFrame de ventas