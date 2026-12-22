# Estadísticas de cuatro enteros

El programa calcula el promedio de cuatro enteros y muestra el intervalo que abarcan. Para ello acumula la suma y compara los valores con los extremos encontrados hasta ese momento.


![Cálculo de suma, promedio, mayor y menor en consola](capturas/vista.png)
## Cómo reproducir la práctica

1. Crea un proyecto de consola x86 con MASM en Visual Studio para Windows. Configura las rutas de inclusión y enlace de Irvine32.
2. Añade `proyecto_mejorado.asm` como archivo de Microsoft Macro Assembler. En el enlazador, agrega `Irvine32.lib` junto con las bibliotecas de Windows `kernel32.lib` y `user32.lib`. Compila y ejecuta el programa.

## Cálculo con cuatro enteros

Introduce 2, 4, 6 y 8. Comprueba que la suma es 20, el promedio es 5 y los extremos son 2 y 8.

[Volver al índice](../README.md)
