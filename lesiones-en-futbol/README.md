# Simulación de lesiones en el fútbol

Dos futbolistas con distinta carga de entrenamiento pueden pasar un número diferente de días de baja. El simulador estima la probabilidad semanal de lesión a partir de los datos de cada jugador y genera un historial por temporada. Los resultados sirven para estudiar el modelo, sin valor diagnóstico.


![Interfaz del simulador de lesiones en el fútbol con resultados y gráficas](capturas/vista.png)
## Cómo reproducir la práctica

1. Usa Python con Tkinter. Ejecuta `python3 -m pip install pandas matplotlib openpyxl`.
2. Ejecuta `python3 excel.py` para crear `Simulador_Lesiones_Data.xlsx`. Si ya editaste ese archivo, conserva una copia antes de volver a generarlo.
3. Abre la interfaz con `python3 simulador_gui.py`. Carga el libro generado e inicia la simulación.

## Comparación entre temporadas

Exporta los resultados y compara el historial de lesiones con los totales acumulados. Repite la prueba para observar la variación entre temporadas.

[Volver al índice](../README.md)
