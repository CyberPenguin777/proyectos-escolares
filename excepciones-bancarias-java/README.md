# Excepciones en operaciones bancarias

Al escribir una letra en un menú que espera un número, el usuario puede corregir la entrada sin reiniciar el programa. La aplicación reproduce ese caso durante una operación bancaria y muestra cómo Java recupera el control después de una excepción.


![Manejo de excepciones y recuperación del menú bancario en Java](capturas/vista.png)
## Cómo reproducir la práctica

1. Instala un JDK 17. Desde esta carpeta ejecuta `javac -encoding UTF-8 -d out Bitacora/src/*.java`.
2. Inicia `java -cp out App`. El [flujo de excepciones](Bitacora/README.md) explica qué ocurre al capturar una entrada inválida.

## Entrada incorrecta

Introduce una letra cuando se solicite una opción numérica. Observa el mensaje y prueba de nuevo con una opción válida.

[Volver al índice](../README.md)
