# 🚀 Guía de Deploy en Railway.app

Esta guía te llevará paso a paso para desplegar tu bot de Telegram en Railway.app y mantenerlo activo 24/7.

---

## 📋 Requisitos Previos

1. ✅ Cuenta de GitHub (para conectar el repositorio)
2. ✅ Cuenta en [Railway.app](https://railway.app) (gratis)
3. ✅ Token del bot de Telegram (de @BotFather)

---

## 🔧 Paso 1: Preparar el Repositorio en GitHub

### 1.1 Crear repositorio en GitHub

1. Ve a [github.com](https://github.com) y crea un nuevo repositorio
2. Nombre sugerido: `unibot-telegram`
3. Marca como **privado** (para proteger tu código)

### 1.2 Subir el código

Abre la terminal en la carpeta del proyecto y ejecuta:

```bash
# Inicializar git (si no está inicializado)
git init

# Agregar todos los archivos
git add .

# Hacer commit
git commit -m "Preparar bot para deploy en Railway"

# Conectar con tu repositorio (reemplaza con tu URL)
git remote add origin https://github.com/TU_USUARIO/unibot-telegram.git

# Subir el código
git branch -M main
git push -u origin main
```

> **⚠️ IMPORTANTE:** El archivo `.env` NO se subirá a GitHub (está en `.gitignore`), esto es correcto por seguridad.

---

## 🚂 Paso 2: Configurar Railway.app

### 2.1 Crear cuenta y nuevo proyecto

1. Ve a [railway.app](https://railway.app)
2. Haz clic en **"Start a New Project"**
3. Selecciona **"Deploy from GitHub repo"**
4. Autoriza Railway para acceder a tu GitHub
5. Selecciona el repositorio `unibot-telegram`

### 2.2 Agregar servicio MySQL

1. En tu proyecto de Railway, haz clic en **"+ New"**
2. Selecciona **"Database"** → **"Add MySQL"**
3. Railway creará automáticamente una base de datos MySQL

### 2.3 Obtener credenciales de MySQL

1. Haz clic en el servicio **MySQL** que acabas de crear
2. Ve a la pestaña **"Variables"**
3. Copia los valores de:
   - `MYSQL_HOST` (o `MYSQLHOST`)
   - `MYSQL_USER` (o `MYSQLUSER`)
   - `MYSQL_PASSWORD` (o `MYSQLPASSWORD`)
   - `MYSQL_DATABASE` (o `MYSQLDATABASE`)

---

## 🔐 Paso 3: Configurar Variables de Entorno

### 3.1 Agregar variables al bot

1. Haz clic en el servicio de tu **bot** (no en MySQL)
2. Ve a la pestaña **"Variables"**
3. Haz clic en **"+ New Variable"** y agrega:

```
TOKEN=
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=
```

> **💡 TIP:** Puedes usar "Add Reference" para conectar automáticamente las variables de MySQL.

### 3.2 Ejemplo de configuración

```
TOKEN=
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=
```

---

## 🗄️ Paso 4: Inicializar la Base de Datos

### 4.1 Conectarse a MySQL desde Railway

**Opción A: Usar Railway CLI (Recomendado)**

1. Instala Railway CLI:
   ```bash
   npm i -g @railway/cli
   ```

2. Inicia sesión:
   ```bash
   railway login
   ```

3. Conecta al proyecto:
   ```bash
   railway link
   ```

4. Abre MySQL:
   ```bash
   railway connect MySQL
   ```

5. Ejecuta el script de inicialización:
   ```sql
   source database.sql;
   ```

**Opción B: Usar un cliente MySQL (TablePlus, MySQL Workbench, etc.)**

1. Descarga [TablePlus](https://tableplus.com/) o [MySQL Workbench](https://www.mysql.com/products/workbench/)
2. Crea una nueva conexión con las credenciales de Railway
3. Abre el archivo `database.sql` y ejecútalo

**Opción C: Desde el código (Automático)**

El bot ya tiene `init_db.py` que inicializa la base de datos automáticamente al arrancar. Railway lo ejecutará en el primer deploy.

---

## ✅ Paso 5: Verificar el Deploy

### 5.1 Ver logs

1. En Railway, haz clic en tu servicio del bot
2. Ve a la pestaña **"Deployments"**
3. Haz clic en el deployment activo
4. Ve a **"View Logs"**

Deberías ver:
```
Bot iniciado...
```

### 5.2 Probar el bot

1. Abre Telegram
2. Busca tu bot
3. Envía `/start`
4. ¡Debería responder!

---

## 💰 Paso 6: Monitorear el Uso

Railway ofrece **$5 USD gratis/mes**. Para un bot pequeño, esto es suficiente.

### Ver uso actual:

1. Ve a tu proyecto en Railway
2. Haz clic en **"Usage"** en la barra lateral
3. Verás:
   - CPU usado
   - RAM usada
   - Créditos restantes

### Estimación de costos:

- **Bot pequeño** (< 100 usuarios): ~$2-3/mes
- **Bot mediano** (100-1000 usuarios): ~$4-5/mes
- **Bot grande** (> 1000 usuarios): Puede exceder el tier gratuito

---

## 🔄 Paso 7: Actualizar el Bot

Cada vez que hagas cambios:

```bash
git add .
git commit -m "Descripción de los cambios"
git push
```

Railway detectará automáticamente los cambios y hará un nuevo deploy.

---

## 🐛 Solución de Problemas

### El bot no inicia

1. **Verifica las variables de entorno:**
   - Ve a Variables en Railway
   - Asegúrate de que `TOKEN` esté correcto

2. **Revisa los logs:**
   - Busca errores en la pestaña "Deployments" → "View Logs"

### Error de conexión a la base de datos

1. **Verifica las credenciales:**
   - Asegúrate de que `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` sean correctos

2. **Verifica que MySQL esté corriendo:**
   - En Railway, ve al servicio MySQL
   - Debe estar en estado "Active"

### El bot se desconecta

1. **Verifica el uso de recursos:**
   - Si excedes el tier gratuito, Railway puede pausar el servicio
   - Ve a "Usage" para verificar

2. **Revisa la configuración de restart:**
   - El archivo `railway.json` ya tiene configurado reinicio automático

---

## 📊 Monitoreo y Mantenimiento

### Logs en tiempo real

```bash
railway logs
```

### Ver estado del servicio

```bash
railway status
```

### Reiniciar el bot

1. En Railway, ve a tu servicio
2. Haz clic en los tres puntos (⋮)
3. Selecciona **"Restart"**

---

## 🎯 Próximos Pasos

- ✅ **Configurar dominio personalizado** (opcional)
- ✅ **Agregar más comandos** al bot
- ✅ **Configurar backups** de la base de datos
- ✅ **Monitorear errores** con servicios como Sentry

---

## 📚 Recursos Adicionales

- [Documentación de Railway](https://docs.railway.app/)
- [python-telegram-bot Docs](https://docs.python-telegram-bot.org/)
- [MySQL en Railway](https://docs.railway.app/databases/mysql)

---

## ❓ Preguntas Frecuentes

### ¿Cuánto cuesta Railway después del tier gratuito?

Railway cobra por uso real:
- **CPU:** ~$0.000463/min
- **RAM:** ~$0.000231/GB/min
- **Disco:** ~$0.25/GB/mes

### ¿Puedo usar PostgreSQL en lugar de MySQL?

Sí, pero tendrías que:
1. Cambiar `mysql-connector-python` por `psycopg2`
2. Modificar `db.py` para usar PostgreSQL
3. Ajustar las consultas SQL si es necesario

### ¿El bot estará activo 24/7?

Sí, Railway mantiene el bot corriendo continuamente mientras tengas créditos disponibles.

### ¿Cómo hago backup de la base de datos?

**Opción 1: Desde Railway CLI**
```bash
railway run mysqldump -u root -p railway > backup.sql
```

**Opción 2: Desde un cliente MySQL**
- Exporta la base de datos usando TablePlus o MySQL Workbench

---

## 🆘 Soporte

Si tienes problemas:

1. **Revisa los logs** en Railway
2. **Verifica las variables de entorno**
3. **Consulta la documentación** de Railway
4. **Contacta soporte** de Railway (muy responsivos)

---

¡Listo! Tu bot ahora está en la nube y funcionando 24/7 🎉
