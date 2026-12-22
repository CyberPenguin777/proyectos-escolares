# Bot universitario

Un estudiante puede consultar en Telegram qué documentos le faltan para avanzar en un trámite. El bot organiza los requisitos por etapas y guarda el progreso en MySQL. Atiende consultas sobre servicio social y residencia profesional, además del proceso de titulación.

## Cómo reproducir la práctica

1. Instala Python 3.11 y MySQL 8. Ejecuta `python3 -m pip install -r requirements.txt`.
2. Copia `.env.example` como `.env`. Configura `TOKEN` con un bot de prueba de BotFather y completa los campos `DB_*` para una base local llamada `unibot`.
3. En una instancia nueva, importa `database.sql` desde MySQL Workbench. Ejecuta `python3 main.py` y deja la terminal abierta.

## Consulta de trámites

Envía `/start` al bot. Sigue el registro con datos de prueba y consulta las fases de un trámite.

[Volver al índice](../README.md)
