import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("cliente.csv")

ventas_reducido = pd.read_csv("ventas.csv")[["producto", "total"]]
print(ventas_reducido.head())

ventas.shape
print((ventas.shape))

print("\nInformación del DataFrame `clientes` (info):")
print(clientes.info())

print("\nResumen estadístico del DataFrame `ventas` (describe):")
print(ventas.describe())

ventas.total
print("\nPrimeras entradas de la columna `total` en `ventas` (head):")
print(ventas.total.head())
clientes.edad
print("\nPrimeras entradas de la columna `edad` en `clientes` (head):")
print(clientes.edad.head())
ventas.index
print("\n`ventas` con nuevo índice `id_venta` - primeras filas:")
print(ventas.index)