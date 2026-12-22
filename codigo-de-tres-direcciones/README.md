# Código de tres direcciones

Antes de generar instrucciones de máquina, un compilador puede dividir una expresión en operaciones sencillas. El código de tres direcciones guarda cada resultado parcial en una variable temporal. Así se puede seguir el orden de las operaciones sin perder de vista qué valor usa cada instrucción.


[Abrir el visualizador en el navegador](https://cyberpenguin777.github.io/proyectos-escolares/codigo-de-tres-direcciones/)

![Visualizador de código de tres direcciones con el Ejercicio 1 abierto](capturas/vista.png)
## Cómo reproducir la práctica

1. Abre [index.html](index.html) en un navegador con acceso a internet para cargar los estilos externos.
2. Resuelve una expresión en papel y compara los pasos con los [ejercicios resueltos](Ejercicios_TAC_Resueltos.md).

## Prioridad de la multiplicación

Para `a + b * c`, calcula primero `t1 = b * c` y después `t2 = a + t1`. Comprueba el resultado con a = 2, b = 3 y c = 4. Debe dar 14.

[Volver al índice](../README.md)
