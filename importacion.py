import pandas as pd

# Ruta del archivo
file_path = "global_house.csv"

# Cargar CSV
df = pd.read_csv(file_path)

# Mostrar información básica
print("Dimensiones del dataset:", df.shape)
print("Columnas:", df.columns.tolist())

# Resumen estadístico
summary = df.describe(include="all")
print(summary)

print("=== PASO 3: TIPOS DE DATOS ===")
print(df.dtypes)


print("\n=== PASO 4: PRIMEROS 5 REGISTROS ===")
print(df.head(5))

print("\n=== PASO 4: ÚLTIMOS 5 REGISTROS ===")
print(df.tail(5))


print("=== PASO 5: ORDENAR POR PRECIO ===")

# 10 propiedades más caras
print("\nPropiedades más caras:")
print(df.sort_values(by="price", ascending=False).head(10))

# 10 propiedades más baratas
print("\nPropiedades más baratas:")
print(df.sort_values(by="price", ascending=True).head(10))




import numpy as np

print("=== PASO 6: MEDIDAS ESTADÍSTICAS ===")

# --- Para precios ---
price = df["price"].dropna().values

mean_price = np.mean(price)
median_price = np.median(price)
std_price = np.std(price)

print("Precio - Media:", mean_price)
print("Precio - Mediana:", median_price)
print("Precio - Desviación estándar:", std_price)

# --- Para tamaño de propiedad ---
size = df["property_size_sqft"].dropna().values

mean_size = np.mean(size)
median_size = np.median(size)
std_size = np.std(size)

print("\nTamaño (sqft) - Media:", mean_size)
print("Tamaño (sqft) - Mediana:", median_size)
print("Tamaño (sqft) - Desviación estándar:", std_size)
  