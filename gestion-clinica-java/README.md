# Gestión clínica en Java

## Para qué sirve

Permite administrar pacientes y especialistas desde la consola y practicar consultas a una base de datos con Java.

## Cómo funciona

El menú dirige cada operación a la clase de pacientes o de especialistas. JDBC comunica la aplicación con MySQL y utiliza el identificador de cada registro para modificarlo.

## Cómo replicarlo

Usa MySQL en el puerto 3306 y una cuenta local de pruebas con permisos para la base `dbtest`. Si la clave anterior se publicó en GitHub, cámbiala primero en MySQL. El programa lee las variables del proceso. Los valores de `.env.example` son una referencia y no se cargan automáticamente.

En macOS o Linux abre Bash en esta carpeta. Define las variables en la misma terminal donde iniciarás la aplicación. Las dos últimas son opcionales.

```bash
read -r -p "Usuario MySQL: " CLINICA_DB_USER
read -rs -p "Contraseña MySQL: " CLINICA_DB_PASSWORD
echo
export CLINICA_DB_USER CLINICA_DB_PASSWORD
export CLINICA_DB_HOST=localhost
export CLINICA_DB_NAME=dbtest
```

Instala un JDK 17 y prepara las tablas de pacientes y especialistas con el [instalador de PHP](../gestion-clinica-php/README.md). La versión Java utiliza solo las variables de MySQL.

```bash
javac -encoding UTF-8 -cp "*" *.java
java -cp ".:*" TestConnection
java -cp ".:*" MenuPrincipal
```

Inicia el menú cuando la prueba confirme la conexión. En Windows usa `.;*` en lugar de `.:*` para incluir el controlador JDBC. Cierra la terminal al terminar.

## Prueba de ejemplo

Agrega un especialista ficticio y consulta la lista. Si usas la misma base en PHP, verifica allí el registro.

[Volver al índice](../README.md)
