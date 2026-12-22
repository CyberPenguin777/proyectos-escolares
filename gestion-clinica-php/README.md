# Gestión clínica en PHP

## Para qué sirve

Permite practicar el registro, la consulta, la edición y la eliminación de pacientes y especialistas desde el navegador.

## Cómo funciona

El inicio de sesión limita el acceso a los formularios. Cada alta, consulta, cambio o baja se refleja en las tablas de MySQL.

## Cómo replicarlo

1. Instala PHP 8 con mysqli y MySQL. En una instancia de pruebas ejecuta `CREATE DATABASE dbtest;` y configura una cuenta local en `Db.php`.
2. Inicia `php -S 127.0.0.1:8000`. Visita `http://127.0.0.1:8000/setup_center_db.php` para crear las tablas y la cuenta inicial.
3. Abre `http://127.0.0.1:8000/login.php` con la cuenta definida en el instalador. Mantén el servidor en tu equipo y ciérralo con Ctrl+C al terminar.

## Prueba de ejemplo

Registra un paciente ficticio, modifica su teléfono y vuelve a buscarlo. Comprueba que el cambio permanece al recargar.

[Volver al índice](../README.md)
