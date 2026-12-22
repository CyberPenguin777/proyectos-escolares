# Estadísticas de cuatro enteros

## Para qué sirve

Sirve para practicar operaciones aritméticas y comparaciones en ensamblador al calcular la suma, el promedio y los extremos de cuatro números.

## Cómo funciona

El programa acumula cuatro enteros, compara cada valor con los extremos actuales y divide la suma entre cuatro para obtener el promedio.

## Cómo replicarlo

1. Configura Visual Studio en Windows con MASM, plataforma x86 y la biblioteca Irvine32. Agrega las rutas de inclusión y enlace de Irvine32 al proyecto de consola.
2. Añade `proyecto_mejorado.asm` como archivo de Microsoft Macro Assembler. Enlaza con `Irvine32.lib`, `kernel32.lib` y `user32.lib`, compila y ejecuta.

## Prueba de ejemplo

Introduce 2, 4, 6 y 8. Comprueba que la suma es 20, el promedio es 5 y los extremos son 2 y 8.

[Volver al índice](../README.md)
