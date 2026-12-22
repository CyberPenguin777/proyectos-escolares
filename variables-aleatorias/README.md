# Generador de variables aleatorias

## Para qué sirve

Ayuda a elegir una distribución para modelar experimentos como contar éxitos o medir tiempos de espera. Incluye Bernoulli, binomial, Poisson, exponencial, gamma y beta.

## Cómo funciona

Cada distribución representa un tipo de experimento. La interfaz toma los parámetros de la distribución elegida y muestra gráficamente los valores generados.

## Cómo replicarlo

1. Comprueba que `python3 -m tkinter` abre una ventana. Instala las bibliotecas con `python3 -m pip install numpy matplotlib scipy pillow`.
2. Mantén `box.png` junto al programa. Ejecuta `python3 generador_app.py.py` con la doble extensión del archivo.
3. Selecciona Bernoulli, introduce una probabilidad de 0.5 y genera una muestra grande.

## Prueba de ejemplo

Comprueba que los resultados se concentran en 0 y 1. Al aumentar la probabilidad a 0.8 deberían aparecer más unos.

[Volver al índice](../README.md)
