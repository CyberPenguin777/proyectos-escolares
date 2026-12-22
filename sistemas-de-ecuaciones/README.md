# Sistemas de ecuaciones lineales

## Para qué sirve

Permite resolver sistemas lineales y comparar un método directo con dos métodos iterativos.

## Cómo funciona

Gauss-Jordan transforma la matriz mediante operaciones por filas. Jacobi y Gauss-Seidel aproximan la solución mediante iteraciones. El segundo utiliza los valores nuevos en la misma iteración.

## Cómo replicarlo

1. Instala un JDK 17 y compila con `javac -encoding UTF-8 *.java`.
2. Ejecuta por separado `java GaussJordan`, `java Jacobi` y `java GaussSeidel`. Introduce los coeficientes y términos independientes que pida cada programa.

## Prueba de ejemplo

Prueba el sistema 4x + y = 6 y x + 3y = 7. La solución es x = 1, y = 2. Sustituye los valores en ambas ecuaciones para verificar el resultado.

[Volver al índice](../README.md)
