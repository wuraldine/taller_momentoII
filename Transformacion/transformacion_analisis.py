import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


clientes = pd.read_csv("cliente.csv")
ventas = pd.read_csv("ventas.csv")


ventas.loc[0:5, ["producto", "total"]] 
print(ventas.loc[0:5, ["producto", "total"]].head())


ventas.iloc[0:5, 0:3]
print(ventas.iloc[0:5, 0:3].head())


ventas.groupby("categoria")["total"].sum()
print(ventas.groupby("categoria")["total"].sum())


grupo = ventas.groupby("canal")
print(grupo)
ventas_online = grupo.get_group("Online")
print(ventas_online.head())


df = pd.merge(ventas, clientes, on="id_cliente")
print(df.head())


df_total = pd.concat([ventas, clientes])
print(df_total.head())