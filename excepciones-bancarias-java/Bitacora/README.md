# Manejo de entradas inválidas

El menú de [App.java](src/App.java) lee la opción con `Scanner.nextInt()`. Si el usuario escribe una letra, Java lanza `InputMismatchException` y deja el texto en el búfer de entrada.

El bloque `catch` muestra un aviso. La llamada a `scanner.nextLine()` descarta el resto de la línea antes de volver al menú con `continue`. Sin esa lectura, el programa volvería a encontrar la misma letra en el siguiente intento.

[Ejecutar la práctica](../README.md)
