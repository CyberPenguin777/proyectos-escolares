# Ahorro para el retiro en ensamblador

El simulador proyecta el saldo de una cuenta al final de cada año y comprueba si alcanza la meta de retiro. La versión modular separa tareas en procedimientos y macros. Compararla con la versión monolítica ayuda a localizar qué parte del cálculo cambia al modificar una aportación.


![Salida en consola del simulador de ahorro para el retiro en ensamblador](capturas/vista.png)
## Cómo reproducir la práctica

1. Prepara MASM para x86 e Irvine32 en Windows. Abre la consola de desarrollo x86 de Visual Studio con la carpeta de Irvine32 en las rutas INCLUDE y LIB.
2. Ejecuta `ml /c /coff modulado.asm` y luego `link /subsystem:console modulado.obj Irvine32.lib kernel32.lib user32.lib`. Inicia `modulado.exe`.
3. Repite los comandos sustituyendo `modulado` por `monolitico`. Compila cada versión por separado.

## Comparación de saldos

Usa el mismo capital inicial y la misma meta en ambas versiones. Mantén fijos el plazo y la tasa. Comprueba que los saldos coinciden año por año y repite el cálculo con una aportación mensual mayor.

[Volver al índice](../README.md)
