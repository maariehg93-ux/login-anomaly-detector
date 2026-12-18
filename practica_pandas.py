import pandas as pd

# Simulamos registros (logs) de inicios de sesión
datos = {
    "usuario": ["ana", "carlos", "ana", "lucia", "pedro", "carlos", "maria", "pedro", "Jason", "Marie"],
    "hora": [9, 14, 3, 11, 2, 16, 10, 4, 3, 15],
    "pais": ["Colombia", "Colombia", "Rusia", "Colombia", "Colombia", "Mexico", "Colombia", "Brasil", "Colombia", "Rusia"],
    "intentos_fallidos": [0, 1, 5, 0, 4, 0, 1, 6, 8, 12]
}

# Convertimos el diccionario en una tabla (DataFrame)
df = pd.DataFrame(datos)

print("--- PRIMEROS REGISTROS ---")
print(df.head())

print("\n--- RESUMEN GENERAL ---")
print(df.info())

# Regla 1: más de 3 intentos fallidos
muchos_intentos = df[df["intentos_fallidos"] > 3]
print("\n--- ALERTAS: MÁS DE 3 INTENTOS FALLIDOS ---")
print(muchos_intentos)

# Regla 2: acceso de madrugada (entre 0 y 5 a. m.)
madrugada = df[df["hora"] <= 5]
print("\n--- ALERTAS: ACCESO DE MADRUGADA ---")
print(madrugada)

# Regla combinada: creamos una nueva columna "sospechoso"
df["sospechoso"] = (
    (df["intentos_fallidos"] > 3) |
    (df["hora"] <= 5) |
    (df["pais"] != "Colombia")
)

print("\n--- TABLA FINAL CON ALERTAS ---")
print(df)

print("\n--- CONTEO DE ACCESOS ---")
print(df["sospechoso"].value_counts())

"pais" != "Colombia"


import matplotlib.pyplot as plt

# 1. Guardamos la tabla analizada en un archivo CSV (ideal para GitHub o Excel/Power BI)
df.to_csv("logs_analizados.csv", index=False)
print("\nArchivo 'logs_analizados.csv' guardado correctamente.")

# 2. Contamos accesos normales vs sospechosos
conteo = df["sospechoso"].value_counts()

# Ordenamos las etiquetas para que sea fácil de leer
etiquetas = ["Normal" if x == False else "Sospechoso" for x in conteo.index]
colores_pastel = ["#C5B4D1", "#E6A8B8"]  # Lavanda suave y rosa empolvado

# 3. Creamos el gráfico
plt.figure(figsize=(6, 4))
barras = plt.bar(etiquetas, conteo.values, color=colores_pastel, edgecolor="#6D4C64", linewidth=0.8)

plt.title("Resumen de Inicios de Sesión", fontsize=13, color="#6D4C64", fontweight="bold")
plt.ylabel("Cantidad de registros", color="#332D32")
plt.ylim(0, max(conteo.values) + 2)

# Ponemos el número exacto encima de cada barra
for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width() / 2, altura + 0.2, str(int(altura)),
             ha="center", va="bottom", fontweight="bold", color="#332D32")

plt.tight_layout()
plt.savefig("grafico_accesos.png", dpi=150)
print("Gráfico 'grafico_accesos.png' guardado correctamente.")
plt.show()
