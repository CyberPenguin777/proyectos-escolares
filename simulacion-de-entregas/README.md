# Simulación de entregas

¿Cuántos pedidos se entregan durante diez minutos de atención? El programa compara una simulación con tiempos medidos en campo. Entre pedidos transcurren de 5 a 60 segundos y cada entrega tarda de 120 a 180 segundos. Los pedidos se procesan en paralelo, de modo que ninguno espera a que termine el anterior.


![Comparación gráfica entre estudio de campo y simulación de entregas](capturas/vista.png)
## Cómo reproducir la práctica

1. Instala las bibliotecas con `python3 -m pip install pandas matplotlib`.
2. Ejecuta `python3 simulacion.py`. Cierra cada figura para avanzar a la siguiente. Consulta también la [exposición](A1T1_EXPOSICIÓN.pdf).

## Un pedido cerca del cierre

Compara los histogramas de tiempos de entrega. Un pedido que llega a los 550 segundos queda pendiente incluso si tarda el mínimo de 120 segundos.

[Volver al índice](../README.md)
