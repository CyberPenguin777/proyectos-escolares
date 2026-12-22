# Pantalla LCD con Arduino

## Para qué sirve

Permite aprender a conectar una pantalla LCD a un Arduino Uno y controlar la duración de los mensajes.

## Cómo funciona

La biblioteca LiquidCrystal envía texto a una pantalla de 16 columnas y dos filas en modo de cuatro bits. El ciclo cambia las frases cada tres segundos.

## Cómo replicarlo

1. Con el Arduino Uno desconectado, conecta RS y E a los pines 2 y 3. Conecta D4 a D7 de la pantalla a los pines 4 a 7 de la placa en orden.
2. Conecta VSS y RW a tierra y VDD a 5 V. Conecta VO al cursor de un potenciómetro de 10 kΩ entre 5 V y tierra. Alimenta la retroiluminación según la ficha del módulo, con resistencia si la requiere.
3. Abre `lcd_display_ino.ino` en Arduino IDE. Acepta la creación de la carpeta del sketch, instala LiquidCrystal, selecciona la placa y el puerto y carga el programa.

## Prueba de ejemplo

Ajusta el contraste hasta leer las dos líneas. Cambia el valor de `t` de 3000 a 1000 y vuelve a cargar el programa para comparar el intervalo.

[Volver al índice](../README.md)
