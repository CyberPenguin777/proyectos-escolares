# Generación de números pseudoaleatorios

Una secuencia puede repartir sus valores de manera uniforme y aun así presentar patrones. El programa compara dos generadores, el de congruencia lineal y el de cuadrado medio. Cada vez que la secuencia cruza la media comienza una nueva racha, también llamada corrida. Una simulación de Monte Carlo ilustra cómo usar números aleatorios para situar enemigos en un escenario.


![Gráficas de dispersión y simulación de Monte Carlo de enemigos](capturas/vista.png)
## Cómo reproducir la práctica

1. Ejecuta `python3 -m pip install numpy matplotlib scipy`.
2. Inicia `python3 simulacion_enemigos.py`. Consulta los primeros valores en la terminal y revisa las gráficas.

## Efecto de la semilla

Cambia la semilla de uno de los generadores y compara el número de corridas con la ejecución anterior.

[Volver al índice](../README.md)
