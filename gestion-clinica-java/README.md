# Gestión clínica en Java

## Para qué sirve

Permite administrar pacientes y especialistas desde la consola y practicar consultas a una base de datos con Java.

## Cómo funciona

El menú dirige cada operación a la clase de pacientes o de especialistas. JDBC comunica la aplicación con MySQL y utiliza el identificador de cada registro para modificarlo.

## Cómo replicarlo

1. Instala un JDK 17 y MySQL. Prepara las tablas de `dbtest` con el [instalador de la práctica en PHP](../gestion-clinica-php/README.md). También puedes copiar las sentencias de creación de pacientes y especialistas de `setup_center_db.php` a MySQL.
2. Ajusta los datos locales de conexión en `CrudPacientes.java`, `CrudEspecialistas.java` y `TestConnection.java`. Compila con `javac -encoding UTF-8 -cp "*" *.java`.
3. Ejecuta `java -cp ".:*" TestConnection` y luego `java -cp ".:*" MenuPrincipal`. En Windows cambia `.:*` por `.;*`.

## Prueba de ejemplo

Agrega un especialista ficticio y consulta la lista. Si usas la misma base en PHP, verifica allí el registro.

[Volver al índice](../README.md)
