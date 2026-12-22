# Sistemas de ecuaciones lineales

Para resolver un sistema lineal, Gauss-Jordan transforma la matriz mediante operaciones por filas. Los métodos iterativos parten de una aproximación y la corrigen en cada ronda. Jacobi toma los valores de la ronda anterior, mientras que Gauss-Seidel aprovecha cada valor en cuanto lo calcula.


![Resolución de un sistema lineal mediante Gauss-Jordan en consola](capturas/vista.png)
## Cómo reproducir la práctica

1. Instala un JDK 17 y compila con `javac -encoding UTF-8 *.java`.
2. Ejecuta `java GaussJordan` para obtener la solución directa. Repite el cálculo con `java Jacobi` o `java GaussSeidel` e indica cuántas iteraciones deseas realizar. Introduce los coeficientes y términos independientes que pida cada programa.

## Comprobación por sustitución

Prueba el sistema 4x + y = 6 y x + 3y = 7. La solución es x = 1, y = 2. Sustituye los valores en ambas ecuaciones para verificar el resultado.

[Volver al índice](../README.md)
