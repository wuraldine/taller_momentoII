import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


clientes = pd.read_csv("cliente.csv")
ventas = pd.read_csv("ventas.csv")

ventas.groupby("categoria")["total"].sum().plot(kind="bar")
plt.title("Total de ventas por categoría")
plt.show()
print("\nTotal de ventas por categoría:")
print(ventas.groupby("categoria")["total"].sum())

sns.countplot(data=ventas, x="metodo_pago")
plt.show()
print("\nConteo de ventas por método de pago:")
print(ventas["metodo_pago"].value_counts())

sns.scatterplot(data=clientes, x="salario", y="puntaje")
plt.title("Relación entre salario y puntaje de clientes")
plt.show()
print("\nRelación entre salario y puntaje de clientes:")
print(clientes[["salario", "puntaje"]].head())
