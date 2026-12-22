# Simulación de entregas

## Para qué sirve

Permite comparar tiempos de entrega simulados con los de un estudio de campo y contar cuántos pedidos quedan pendientes.

## Cómo funciona

Durante diez minutos simulados llegan pedidos cada 5 a 60 segundos. Cada entrega tarda entre 120 y 180 segundos. El programa cuenta las entregas que terminan dentro del periodo y las compara con datos de campo. Los pedidos se calculan de forma independiente, sin una fila de espera.

## Cómo replicarlo

1. Instala las bibliotecas con `python3 -m pip install pandas matplotlib`.
2. Ejecuta `python3 simulacion.py`. Cierra cada figura para avanzar a la siguiente. Consulta también la [exposición](A1T1_EXPOSICIÓN.pdf).

## Prueba de ejemplo

Compara los histogramas de tiempos de entrega. Un pedido que llega a los 550 segundos queda pendiente incluso si tarda el mínimo de 120 segundos.

[Volver al índice](../README.md)
