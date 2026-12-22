# Simulación de lesiones en el fútbol

## Para qué sirve

Permite explorar cómo varía la cantidad de lesiones a lo largo de una temporada simulada de fútbol.

## Cómo funciona

La hoja de cálculo define la temporada y los jugadores. El modelo ajusta la frecuencia de lesiones según la actividad de cada jugador y simula sucesos aleatorios. Es un ejercicio estadístico y carece de validez clínica.

## Cómo replicarlo

1. Usa Python con Tkinter. Ejecuta `python3 -m pip install pandas matplotlib openpyxl`.
2. Ejecuta `python3 excel.py` para crear `Simulador_Lesiones_Data.xlsx`. Si ya editaste ese archivo, conserva una copia antes de volver a generarlo.
3. Abre `python3 simulador_gui.py`, carga el libro generado y ejecuta la simulación.

## Prueba de ejemplo

Exporta los resultados y compara el historial de lesiones con los totales acumulados. Repite la prueba para observar la variación entre temporadas.

[Volver al índice](../README.md)
