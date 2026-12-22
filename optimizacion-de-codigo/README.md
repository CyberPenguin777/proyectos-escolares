# Optimización de código

Buscar un dato en una lista puede exigir recorrerla completa. Un conjunto acelera las consultas repetidas, aunque construirlo también cuesta tiempo. El segundo ejercicio usa `timeit` para medir las búsquedas. El tiempo de crear el conjunto queda fuera de la medición. Los otros experimentos comparan formas de sumar enteros y de calcular órbitas con NumPy.


![Comparativa de tiempos de ejecución en los tres ejercicios de Python](capturas/vista.png)
## Cómo reproducir la práctica

1. Instala NumPy con `python3 -m pip install numpy`.
2. Para comparar búsquedas ejecuta `python3 Ejercicio2.py`. La lista contiene un millón de elementos. Para las sumas usa `python3 Ejercicio1.py` y para las órbitas, `python3 Ejercicio3.py`.

## Cómo interpretar los tiempos

Registra los tiempos en tres ejecuciones. Antes de decidir qué método es más rápido, comprueba que ambas versiones producen resultados equivalentes.

[Volver al índice](../README.md)
