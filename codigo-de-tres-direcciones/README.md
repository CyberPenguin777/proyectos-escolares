# Código de tres direcciones

## Para qué sirve

Ayuda a entender cómo un compilador representa operaciones aritméticas antes de generar código de máquina.

## Cómo funciona

Una expresión compleja se divide en instrucciones cortas. Las variables temporales conservan resultados intermedios y permiten seguir el orden de evaluación.

## Cómo replicarlo

1. Abre [index.html](index.html) en un navegador con acceso a internet para cargar los estilos externos.
2. Resuelve una expresión en papel y compara los pasos con los [ejercicios resueltos](Ejercicios_TAC_Resueltos.md).

## Prueba de ejemplo

Para `a + b * c`, calcula primero `t1 = b * c` y después `t2 = a + t1`. Comprueba el resultado con a = 2, b = 3 y c = 4. Debe dar 14.

[Volver al índice](../README.md)
