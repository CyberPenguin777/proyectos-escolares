# Máximo y mínimo de un arreglo

## Para qué sirve

Ayuda a interpretar cómo se buscan los valores extremos de un arreglo en ensamblador x64.

## Cómo funciona

El algoritmo recorre un arreglo y conserva el menor y el mayor valor encontrados. Las diapositivas ayudan a relacionar cada comparación con las instrucciones de ensamblador.

## Cómo replicarlo

1. Abre [index.html](index.html) con las imágenes en la misma carpeta.
2. Consulta [max_min.asm](max_min.asm). Identifica el arreglo, los registros y los saltos. Para ensamblar el archivo usa la consola x64 de Visual Studio con `ml64 /c max_min.asm`.

## Prueba de ejemplo

Traza en papel el recorrido de 4, 2, 9 y 3. Al finalizar, el mínimo debe seguir en 2 y el máximo en 9.

[Volver al índice](../README.md)
