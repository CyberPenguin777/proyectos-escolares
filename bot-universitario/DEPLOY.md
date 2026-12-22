# Despliegue del bot universitario en Railway

El bot consulta Telegram de forma continua. Basta con un proceso activo por token. Detén la copia local antes de iniciar el servicio remoto.

## Preparar la base de datos

Crea un servicio MySQL. En una instancia nueva, importa [database.sql](database.sql) con una cuenta que pueda crear la base `unibot`. Si ya existe, revisa las tablas antes de ejecutar el archivo. Para el bot, usa una cuenta con permisos limitados a esa base.

## Configurar el servicio

Conecta el repositorio y selecciona `/bot-universitario` como directorio de trabajo. Configura el inicio con `python main.py` según [railway.json](railway.json).

En el panel de variables del bot, asigna el token de BotFather a `TOKEN`. Usa la dirección interna de MySQL en el puerto 3306 y completa los datos de conexión. Puedes vincular las variables del servicio de base de datos desde el panel.

```dotenv
TOKEN=
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=
```

Guarda los valores únicamente en el entorno de ejecución. Si una credencial se publicó, revócala y configura su reemplazo antes del despliegue.

## Verificar el registro

Envía `/start` y completa el registro con datos de prueba. Reinicia el servicio y comprueba que el bot recuerda tu avance. Si hay un conflicto de conexión con Telegram, revisa si otro proceso usa el mismo token.
