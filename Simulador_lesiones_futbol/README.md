# Simulador de lesiones deportivas (GUI)

Este proyecto es una herramienta visual desarrollada en Python para simular el riesgo de lesiones de una plantilla de jugadores a lo largo de una temporada. Utiliza un modelo probabilístico basado en la carga de entrenamiento, minutos de partido y un factor de resistencia individual.

## 📋 Características

- **Interfaz Gráfica (GUI):** Construida con `tkinter`, permite una interacción sencilla y amigable.
- **Configuración Flexible:** Carga de parámetros de simulación y perfiles de jugadores desde archivos Excel.
- **Simulación Estocástica:**
  - Simula día a día entrenamientos y partidos durante una temporada configurada (ej. 34 semanas).
  - Calcula la probabilidad de lesión basada en una función lambda de riesgo acumulado.
- **Visualización de Resultados:**
  - Tablas resúmen con estadísticas de lesiones, días de baja y minutos jugados.
  - **Gráficos Interactivos:**
    - Gráfico de barras de días de baja por jugador.
    - Gráfico de dispersión (Scatter plot) correlacionando Resistencia vs. Días de Baja.
    - **Funcionalidad "Click-to-inspect":** Haz clic en los puntos del gráfico para ver el detalle del jugador.
- **Exportación:** Permite guardar los resultados consolidados y el historial detallado de lesiones en un archivo Excel.

## 🛠️ Requisitos del sistema

Para ejecutar este proyecto necesitas **Python 3.8+** y las siguientes librerías externas:

- `pandas`: Manipulación de datos y lectura/escritura de Excel.
- `matplotlib`: Generación de gráficos integrados en la GUI.
- `openpyxl`: Motor para soporte de archivos `.xlsx`.

### Instalación de dependencias

Ejecuta el siguiente comando en tu terminal:

```bash
pip install pandas matplotlib openpyxl graphviz
```

> **Nota:** `tkinter` suele venir preinstalado con Python. Si experimentas errores, asegúrate de tener instalada la librería TCL/TK en tu sistema.

## 🚀 Instrucciones de uso

### 1. Generar Datos de Prueba (Opcional)
Si no tienes un archivo de configuración listo, puedes generar uno por defecto con 18 jugadores y parámetros estándar ejecutando:

```bash
python excel.py
```
Esto creará el archivo `Simulador_Lesiones_Data.xlsx` en tu directorio actual.

### 2. Ejecutar la Aplicación
Inicia la interfaz gráfica del simulador:

```bash
python simulador_gui.py
```

### 3. Flujo en la aplicación
1. **Cargar Excel:** Presiona el botón para cargar el archivo `Simulador_Lesiones_Data.xlsx` (o tu propio archivo).
2. **Revisar Datos:** Los jugadores aparecerán en la lista de la izquierda (sin editar por defecto, a menos que uses el botón "Editar Config").
3. **Ejecutar Simulación:** Haz clic en "Ejecutar Simulación".
4. **Analizar:**
    - Observa la tabla de **Resultados Acumulados** a la derecha.
    - Interactúa con gráfica de dispersión a la derecha (puntos azules) haciendo clic para ver quién es quién.
    - Selecciona un jugador de la lista izquierda para ver su **historial de lesiones** específico en la tabla inferior izquierda.
5. **Exportar:** Guarda los resultados en un nuevo Excel si lo deseas.

## 📂 Estructura del proyecto

- `simulador_gui.py`: **Script principal**. Contiene la lógica de simulación (`Simulador`) y la interfaz gráfica (`AppGUI`).
- `excel.py`: Script auxiliar para generar un archivo Excel (`.xlsx`) con datos de prueba válidos.

## ⚙️ Personalización del Excel de entrada

El archivo Excel debe contener dos hojas (o el programa intentará detectarlas inteligentemente):

1. **CONFIG**: Claves y valores para parámetros como `PARTIDOS_TEMPORADA`, `FECHA_INICIO`, `LAMBDA_BASE_MEDIA`, etc.
2. **JUGADORES**: Tabla con columnas como:
    - `Nombre`
    - `Factor_Resistencia` (ej. 1.0, 1.1)
    - `Minutos_Media_Partido`
    - `Probabilidad_Jugar_Partido` (0.0 a 1.0)
