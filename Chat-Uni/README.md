# UniBot - Bot de Telegram para Gestión Universitaria

Bot de Telegram para gestionar trámites universitarios con seguimiento de procesos y documentación.

## 🚀 Deploy en Railway.app

Este bot está preparado para desplegarse en **Railway.app** y estar activo 24/7.

### Guía Completa de Deploy

Lee el archivo [DEPLOY.md](DEPLOY.md) para instrucciones detalladas paso a paso.

### Resumen Rápido

1. Sube el código a GitHub
2. Crea un proyecto en [Railway.app](https://railway.app)
3. Agrega servicio MySQL
4. Configura variables de entorno
5. ¡Listo! El bot estará activo 24/7

---

## 📦 Instalación Local

### Requisitos

- Python 3.10+
- MySQL 8.0+
- Token de bot de Telegram

### Pasos

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/unibot-telegram.git
   cd unibot-telegram
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar variables de entorno:**
   
   Copia `.env.example` a `.env` y completa los valores:
   ```bash
   cp .env.example .env
   ```

   Edita `.env`:
   ```
   TOKEN=tu_token_de_telegram
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=tu_password
   DB_NAME=unibot
   ```

4. **Inicializar la base de datos:**
   ```bash
   python init_db.py
   ```

5. **Ejecutar el bot:**
   ```bash
   python main.py
   ```

---

## 🗂️ Estructura del Proyecto

```
CHATBOT/
├── main.py              # Punto de entrada principal
├── config.py            # Configuración y variables de entorno
├── db.py               # Funciones de base de datos
├── init_db.py          # Script de inicialización de BD
├── database.sql        # Schema de la base de datos
├── handlers/           # Manejadores de comandos y callbacks
│   ├── __init__.py
│   ├── auth.py        # Autenticación (login/registro)
│   ├── menu.py        # Menú principal
│   ├── procesos.py    # Gestión de procesos
│   └── documentos.py  # Descarga de documentos
├── utils/             # Utilidades
│   ├── __init__.py
│   └── keyboards.py   # Teclados inline
├── docs/              # Documentos descargables
├── requirements.txt   # Dependencias Python
├── Procfile          # Configuración para Railway
├── railway.json      # Configuración de deploy
├── .env.example      # Plantilla de variables de entorno
└── DEPLOY.md         # Guía de deploy en Railway

```

---

## 🎯 Funcionalidades

### Para Estudiantes

- ✅ Registro y autenticación
- ✅ Seguimiento de procesos universitarios
- ✅ Descarga de documentos necesarios
- ✅ Marcado de fases completadas
- ✅ Reinicio de progreso

### Procesos Disponibles

1. **Proceso de Titulación**
   - Solicitud de título
   - Revisión de documentos
   - Pago de derechos
   - Entrega de título

2. **Proceso de Inscripción**
   - Registro en línea
   - Pago de cuotas
   - Selección de materias
   - Confirmación

3. **Proceso de Reinscripción**
   - Actualización de datos
   - Pago de cuotas
   - Confirmación

---

## 🔧 Comandos del Bot

- `/start` - Iniciar el bot
- `/delete_my_account` - Eliminar cuenta
- `/reset_progress` - Reiniciar progreso

---

## 🗄️ Base de Datos

### Tablas

- `usuarios` - Información de usuarios
- `procesos` - Tipos de procesos disponibles
- `fases` - Fases de cada proceso
- `avance` - Progreso de usuarios
- `documentos` - Archivos descargables

### Schema

Ver archivo `database.sql` para el schema completo.

---

## 🛠️ Tecnologías

- **Python 3.10+**
- **python-telegram-bot 22.5** - Framework del bot
- **MySQL 8.0+** - Base de datos
- **bcrypt** - Encriptación de contraseñas
- **python-dotenv** - Gestión de variables de entorno

---

## 📝 Variables de Entorno

| Variable | Descripción | Ejemplo |
|----------|-------------|---------|
| `TOKEN` | Token del bot de Telegram | `7123456789:AAHdq...` |
| `DB_HOST` | Host de MySQL | `localhost` |
| `DB_USER` | Usuario de MySQL | `root` |
| `DB_PASSWORD` | Contraseña de MySQL | `password123` |
| `DB_NAME` | Nombre de la base de datos | `unibot` |

---

## 🚀 Deploy en Producción

### Railway.app (Recomendado)

Ver [DEPLOY.md](DEPLOY.md) para instrucciones completas.

**Ventajas:**
- ✅ $5 USD gratis/mes
- ✅ MySQL incluido
- ✅ Deploy automático desde GitHub
- ✅ Activo 24/7

### Otras Opciones

- **Render.com** - Tier gratuito con PostgreSQL
- **PythonAnywhere** - Limitado a 100s CPU/día
- **Oracle Cloud** - Gratis para siempre (requiere más configuración)

---

## 🐛 Solución de Problemas

### Error: "TOKEN no encontrado"

Asegúrate de que el archivo `.env` existe y contiene `TOKEN=...`

### Error de conexión a MySQL

Verifica que:
1. MySQL esté corriendo
2. Las credenciales en `.env` sean correctas
3. La base de datos `unibot` exista

### El bot no responde

1. Verifica que el bot esté corriendo
2. Revisa los logs en la terminal
3. Verifica que el TOKEN sea válido

---

## 📊 Monitoreo

### Logs Locales

Los logs se muestran en la terminal donde ejecutas `python main.py`.

### Logs en Railway

1. Ve a tu proyecto en Railway
2. Haz clic en el servicio del bot
3. Ve a "Deployments" → "View Logs"

---

## 🔐 Seguridad

- ✅ Contraseñas encriptadas con bcrypt
- ✅ Variables de entorno para credenciales
- ✅ `.env` en `.gitignore`
- ✅ Validación de entrada de usuarios

---

## 📚 Recursos

- [Documentación python-telegram-bot](https://docs.python-telegram-bot.org/)
- [Railway.app Docs](https://docs.railway.app/)
- [MySQL Docs](https://dev.mysql.com/doc/)

---

## 📄 Licencia

Este proyecto es de uso educativo.

---

## 👨‍💻 Autor

Desarrollado para gestión de trámites universitarios.

---

## 🆘 Soporte

Para problemas o preguntas:
1. Revisa [DEPLOY.md](DEPLOY.md)
2. Consulta los logs
3. Verifica las variables de entorno

---

¡Gracias por usar UniBot! 🎓
