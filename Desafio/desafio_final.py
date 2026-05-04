import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("cliente.csv")

ventas = ventas.dropna()
clientes = clientes.dropna()

ventas = ventas.drop_duplicates()
clientes = clientes.drop_duplicates()

ventas["fecha_venta"] = pd.to_datetime(ventas["fecha_venta"], errors="coerce")

ventas = ventas.fillna(0)
clientes = clientes.fillna(0)
clientes["salario"] = pd.to_numeric(clientes["salario"].astype(str).str.replace(r"[^0-9-]", "", regex=True), errors="coerce").fillna(0)

df = pd.merge(ventas, clientes, on="id_cliente")

ingresos_categoria = df.groupby("categoria")["total"].sum().sort_values(ascending=False)
print("\n1. ¿Qué categoría genera más ingresos?")
print(ingresos_categoria)
print(f"RESPUESTA: {ingresos_categoria.idxmax()}")

canal_ventas = df.groupby("canal")["total"].sum().sort_values(ascending=False)
print("\n2. ¿Qué canal vende más?")
print(canal_ventas)
print(f"RESPUESTA: {canal_ventas.idxmax()}")

salario_vs_compras = df.groupby("salario")["total"].sum()
print("\n3. ¿Clientes con mayor salario compran más?")
print(salario_vs_compras)
alto = df.loc[df["salario"] > df["salario"].median(), "total"].mean()
bajo = df.loc[df["salario"] <= df["salario"].median(), "total"].mean()
print(f"Promedio compras salario alto: {alto:,.0f}")
print(f"Promedio compras salario bajo: {bajo:,.0f}")
print(f"RESPUESTA: {'Si' if alto > bajo else 'No'}")

metodo_pago = df["metodo_pago"].value_counts()
print("\n4. ¿Qué método de pago es más usado?")
print(metodo_pago)
print(f"RESPUESTA: {metodo_pago.idxmax()}")

top_clientes = df.groupby("nombre")["id_cliente"].count().sort_values(ascending=False).head(5)
print("\n5. ¿Top 5 clientes con más compras?")
print(top_clientes)

mayores_ventas = df.loc[df["total"] > 100000]
print(mayores_ventas)

primeras_filas = df.iloc[0:5, 0:3]
print(primeras_filas)

df_extra = df.copy()
df_concat = pd.concat([df, df_extra])
print(df_concat.shape)

plt.figure()
ingresos_categoria.plot(kind="bar")
plt.tight_layout()
plt.savefig("grafico_categorias.png")
plt.show()

plt.figure()
metodo_pago.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.tight_layout()
plt.savefig("grafico_metodo_pago.png")
plt.show()

plt.figure()
sns.scatterplot(data=df, x="salario", y="total")
plt.tight_layout()
plt.savefig("grafico_salario_vs_compras.png")
plt.show()