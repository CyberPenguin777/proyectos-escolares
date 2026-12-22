# Bot universitario

## Para qué sirve

Permite consultar los requisitos y seguir el avance del servicio social, la residencia profesional y la titulación desde Telegram.

## Cómo funciona

El bot organiza los trámites por fases. Telegram recibe las consultas y MySQL conserva el avance de cada estudiante y los documentos asociados.

## Cómo replicarlo

1. Instala Python 3.11 y MySQL 8. Ejecuta `python3 -m pip install -r requirements.txt`.
2. Copia `.env.example` como `.env`. Configura `TOKEN` con un bot de prueba de BotFather y completa los campos `DB_*` para una base local llamada `unibot`.
3. En una instancia nueva, importa `database.sql` desde MySQL Workbench. Ejecuta `python3 main.py` y deja la terminal abierta.

## Prueba de ejemplo

Envía `/start` al bot. Sigue el registro con datos de prueba y consulta las fases de un trámite.

[Volver al índice](../README.md)
