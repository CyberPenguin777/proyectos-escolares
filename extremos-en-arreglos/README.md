# Máximo y mínimo de un arreglo

Para encontrar los extremos de un arreglo basta recorrerlo una vez. El programa toma el primer elemento como mínimo y máximo provisional. Cada vez que lee un valor fuera de ese intervalo, actualiza el registro correspondiente.


[Abrir la presentación en el navegador](https://cyberpenguin777.github.io/proyectos-escolares/extremos-en-arreglos/)

![Simulador interactivo de registros, banderas y memoria en la diapositiva 7](capturas/vista.png)
## Cómo abrir la presentación

1. Abre [index.html](index.html) con las imágenes en la misma carpeta.
2. Consulta [max_min.asm](max_min.asm). Observa cómo cambian los registros al recorrer el arreglo. Para ensamblar el archivo usa la consola x64 de Visual Studio con `ml64 /c max_min.asm`.

## Seguimiento de los registros

Traza en papel el recorrido de 4, 2, 9 y 3. Al finalizar, el mínimo debe seguir en 2 y el máximo en 9.

[Volver al índice](../README.md)
