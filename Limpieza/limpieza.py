import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("cliente.csv")


def print_section(title: str):
	print('\n' + title)
	print('-' * len(title))


def print_before_after(name: str, before: pd.DataFrame, after: pd.DataFrame, cols=None, n=5):
	print_section(f"{name} — ANTES (shape: {before.shape})")
	print(before[cols].head(n) if cols is not None else before.head(n))
	print_section(f"{name} — DESPUÉS (shape: {after.shape})")
	print(after[cols].head(n) if cols is not None else after.head(n))


clientes = pd.read_csv("cliente.csv")
ventas = pd.read_csv("ventas.csv")

print_section("Carga inicial")
print("Clientes shape:", clientes.shape)
print(clientes.head())

# Paso 1: eliminar filas con nulos (ejemplo)
clientes_before = clientes.copy()
clientes_sin_nulos = clientes.dropna()
print_before_after("Eliminar filas con nulos", clientes_before, clientes_sin_nulos)

# Paso 2: reemplazar edad nula por 0
clientes_before = clientes_sin_nulos.copy()
clientes_filled = clientes_sin_nulos.copy()
if "edad" in clientes_filled.columns:
	clientes_filled["edad"] = clientes_filled["edad"].fillna(0)
print_before_after("Reemplazar edad nula por 0", clientes_before, clientes_filled, cols=[c for c in ["edad"] if c in clientes_filled.columns])

# Paso 3: eliminar duplicados
clientes_before = clientes_filled.copy()
clientes_no_dup = clientes_filled.drop_duplicates()
print_before_after("Eliminar duplicados", clientes_before, clientes_no_dup)

# Paso 4: convertir columnas numéricas
clientes_before = clientes_no_dup.copy()
clientes_conv = clientes_no_dup.copy()
for col in ["edad", "salario"]:
	if col in clientes_conv.columns:
		clientes_conv[col] = pd.to_numeric(clientes_conv[col], errors="coerce")
print_before_after("Convertir a numérico (edad, salario)", clientes_before, clientes_conv, cols=[c for c in ["edad", "salario"] if c in clientes_conv.columns])

# Paso 5: limpiar texto
clientes_before = clientes_conv.copy()
clientes_text = clientes_conv.copy()
if "ciudad" in clientes_text.columns:
	clientes_text["ciudad"] = clientes_text["ciudad"].astype(str).str.strip().str.title()
if "activo" in clientes_text.columns:
	clientes_text["activo"] = clientes_text["activo"].astype(str).str.upper()
print_before_after("Limpiar texto (ciudad, activo)", clientes_before, clientes_text, cols=[c for c in ["ciudad", "activo"] if c in clientes_text.columns])

# Paso 6: convertir fechas
clientes_before = clientes_text.copy()
clientes_dates = clientes_text.copy()
if "fecha_registro" in clientes_dates.columns:
	clientes_dates["fecha_registro"] = pd.to_datetime(clientes_dates["fecha_registro"], dayfirst=True, errors='coerce')
print_before_after("Convertir fecha_registro a datetime", clientes_before, clientes_dates, cols=["fecha_registro"] if "fecha_registro" in clientes_dates.columns else None)

ventas_before = ventas.copy()
if "fecha_venta" in ventas.columns:
	ventas_after = ventas.copy()
	ventas_after["fecha_venta"] = pd.to_datetime(ventas_after["fecha_venta"], dayfirst=True, errors='coerce')
	print_before_after("Convertir fecha_venta a datetime", ventas_before, ventas_after, cols=["fecha_venta"]) 
else:
	print_section("Ventas: no se encontró columna 'fecha_venta' para convertir")
