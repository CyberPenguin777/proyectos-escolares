# Ahorro para el retiro en ensamblador

## Para qué sirve

Permite comparar dos formas de programar el mismo cálculo de ahorro para el retiro.

## Cómo funciona

El simulador pide una meta y el ahorro mensual. Permite estudiar cómo cambia la organización del código al separar las tareas en procedimientos y macros.

## Cómo replicarlo

1. Prepara MASM para x86 e Irvine32 en Windows. Abre la consola de desarrollo x86 de Visual Studio con la carpeta de Irvine32 en las rutas INCLUDE y LIB.
2. Ejecuta `ml /c /coff modulado.asm` y luego `link /subsystem:console modulado.obj Irvine32.lib kernel32.lib user32.lib`. Inicia `modulado.exe`.
3. Repite los comandos sustituyendo `modulado` por `monolitico`. Compila cada versión por separado.

## Prueba de ejemplo

Introduce la misma meta y aportación en ambas versiones. Compara los resultados y localiza dónde valida cada programa los datos.

[Volver al índice](../README.md)
