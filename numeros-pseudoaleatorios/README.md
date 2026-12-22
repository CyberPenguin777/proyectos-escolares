# Generación de números pseudoaleatorios

## Para qué sirve

Sirve para evaluar si una secuencia de números presenta patrones que puedan afectar una simulación.

## Cómo funciona

La congruencia lineal y el cuadrado medio generan secuencias a partir de una semilla. El programa usa una prueba de uniformidad y cuenta las corridas. Después simula posiciones y tipos de enemigos mediante Monte Carlo.

## Cómo replicarlo

1. Ejecuta `python3 -m pip install numpy matplotlib scipy`.
2. Inicia `python3 simulacion_enemigos.py`. Consulta los primeros valores en la terminal y revisa las gráficas.

## Prueba de ejemplo

Cambia la semilla de uno de los generadores y compara la secuencia, el valor p y el número de corridas con la ejecución anterior.

[Volver al índice](../README.md)
