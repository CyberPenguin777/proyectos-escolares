# Pantalla LCD con Arduino

Un Arduino Uno muestra mensajes de dos líneas en una pantalla de 16 columnas. La biblioteca LiquidCrystal envía cada dato en dos bloques de cuatro bits, lo que reduce a cuatro el número de pines dedicados a datos. Cada mensaje permanece visible durante tres segundos.

[Ver la demostración en TikTok](https://www.tiktok.com/@cyber_penguin777/video/7523409154011122952)

## Montaje

![Conexiones entre Arduino Uno y la pantalla LCD](/assets/circuito.png)

1. Con el Arduino Uno desconectado, conecta RS y E a los pines 2 y 3. Conecta D4 a D7 de la pantalla a los pines 4 a 7 de la placa en orden.
2. Conecta VSS y RW a tierra y VDD a 5 V. Conecta VO al cursor de un potenciómetro de 10 kΩ entre 5 V y tierra. Alimenta la retroiluminación según la ficha del módulo, con resistencia si la requiere.
3. Abre `lcd_display_ino.ino` en Arduino IDE. Acepta la creación de la carpeta del programa e instala LiquidCrystal. Elige la placa y el puerto antes de cargarlo.

## Duración de los mensajes

Ajusta el contraste hasta leer las dos líneas. Cambia el valor de `t` de 3000 a 1000 y vuelve a cargar el programa para comparar el intervalo.

[Volver al índice](../README.md)
