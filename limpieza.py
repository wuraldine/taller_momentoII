import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv('ventas.csv')
clientes = pd.read_csv('cliente.csv')

clientes_sin_nulos = clientes.dropna() # Elimina filas con valores nulos del DataFrame de clientes
print("DataFrame de clientes sin valores nulos:")
print(clientes_sin_nulos) # Muestra el DataFrame de clientes sin valores n

clientes["edad"] = clientes["edad"].fillna(0) # Rellena los valores nulos de la columna 'edad' con 0
print("DataFrame de clientes con valores nulos de 'edad' rellenados con 0:")
print(clientes) # Muestra el DataFrame de clientes con los valores nulos de 'edad' rellenados con 0

