# Generador de variables aleatorias

¿Cómo cambia una muestra cuando aumenta la probabilidad de éxito? La aplicación dibuja la distribución de los valores generados y permite variar sus parámetros. Por ejemplo, Bernoulli modela un resultado binario y la distribución exponencial describe tiempos de espera.


![Ventana principal del generador de variables aleatorias](capturas/vista.png)
## Cómo reproducir la práctica

1. Comprueba que `python3 -m tkinter` abre una ventana. Instala las bibliotecas con `python3 -m pip install numpy matplotlib scipy pillow`.
2. Mantén `box.png` junto al programa. Ejecuta `python3 generador_app.py.py` desde esa carpeta.
3. Elige Bernoulli con una probabilidad de 0.5. Genera una muestra grande.

## Un experimento con dos resultados

Comprueba que los resultados se concentran en 0 y 1. Al aumentar la probabilidad a 0.8 deberían aparecer más unos.

[Volver al índice](../README.md)
