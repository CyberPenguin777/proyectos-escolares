import pandas as pd

# 1. Configuración general
config_data = {
    "Key": [
        "PARTIDOS_TEMPORADA", 
        "FECHA_INICIO", 
        "LAMBDA_BASE_MEDIA", 
        "PESO_ENTRENAMIENTO", 
        "PESO_MINUTOS_JUGADOS", 
        "MIN_DIAS_BAJA", 
        "MAX_DIAS_BAJA"
    ],
    "Value": [34, "2025-11-24", 0.05, 0.005, 0.001, 1, 15]
}

# 2. Lista de los 18 jugadores originales
jugadores_data = {
    "Nombre": [
        "Martín Silva", "Javier González", "Andrés López", "Ricardo Pérez", 
        "Carlos Romero", "Pablo Díaz", "Miguel Torres", "Sebastián Castro", 
        "Nicolás Vargas", "Diego Herrera", "Juan Méndez", "Luis Soto", 
        "Emilio Guzmán", "Alejandro Ruiz", "Esteban Ríos", "Roberto Peña", 
        "Fernando Vidal", "Gabriel Rojas"
    ],
    "Factor_Resistencia": [
        1.2, 1.1, 1.0, 0.9, 1.0, 1.05, 1.1, 1.0, 0.95, 
        1.0, 1.0, 0.9, 1.2, 0.8, 1.0, 0.95, 1.1, 1.0
    ],
    "Minutos_Media_Partido": [
        90, 85, 80, 75, 88, 80, 70, 80, 90, 
        85, 80, 30, 45, 20, 35, 40, 50, 5
    ],
    "Probabilidad_Jugar_Partido": [
        0.98, 0.95, 0.90, 0.88, 0.92, 0.91, 0.85, 0.90, 0.96, 
        0.90, 0.90, 0.60, 0.70, 0.50, 0.65, 0.75, 0.80, 0.10
    ]
}

# 3. Creación de DataFrames
df_config = pd.DataFrame(config_data)
df_jugadores = pd.DataFrame(jugadores_data)

# 4. Generación del archivo Excel
nombre_archivo = "Simulador_Lesiones_Data.xlsx"
with pd.ExcelWriter(nombre_archivo, engine="openpyxl") as writer:
    df_config.to_excel(writer, sheet_name="CONFIG", index=False)
    df_jugadores.to_excel(writer, sheet_name="JUGADORES", index=False)

print(f"Archivo '{nombre_archivo}' generado con los 18 jugadores.")