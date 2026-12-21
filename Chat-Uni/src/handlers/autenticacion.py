"""
Módulo de manejadores de autenticación
Maneja login y registro de usuarios
"""

from telegram import Update
from telegram.ext import ContextTypes
import database as db
from .comandos import cmd_inicio
from .menu import mostrar_menu_principal

# Estado de usuario en memoria (temporal)
# TODO: Mover a Redis o BD para persistencia entre reinicios
estado = {}  # user_id -> {modo, paso, datos}


async def solicitar_login(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Inicia el proceso de login solicitando el correo
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    query = update.callback_query
    await query.answer()

    user = query.from_user.id
    estado[user] = {"modo": "login", "paso": 1}
    await query.edit_message_text("✉ Ingresa tu correo:", parse_mode="Markdown")


async def procesar_login(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Procesa los pasos del login (correo y contraseña)
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    user = update.effective_user.id
    paso = estado[user]["paso"]

    if paso == 1:
        # Guardar correo y solicitar contraseña
        estado[user]["correo"] = update.message.text
        estado[user]["paso"] = 2
        await update.message.reply_text("🔑 Ingresa tu contraseña:", parse_mode="Markdown")

    elif paso == 2:
        # Verificar credenciales
        password = update.message.text
        correo = estado[user]["correo"]

        usuario = db.verificar_usuario(correo, password)

        if usuario:
            # Login exitoso
            estado.pop(user)
            await update.message.reply_text("✅ Sesión iniciada correctamente.")
            return await mostrar_menu_principal(update, context)
        else:
            # Credenciales incorrectas - volver al inicio
            await update.message.reply_text("❌ Credenciales incorrectas. Vuelve a intentarlo o regístrate.")
            estado.pop(user)
            await cmd_inicio(update, context)


async def solicitar_registro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Inicia el proceso de registro solicitando el nombre
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    query = update.callback_query
    await query.answer()

    user = query.from_user.id
    estado[user] = {"modo": "register", "paso": 1}
    await query.edit_message_text("📝 Ingresa tus NOMBRES: (sin apellidos)", parse_mode="Markdown")


async def procesar_registro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Procesa los pasos del registro (nombres, apellidos, correo, contraseña)
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    user = update.effective_user.id
    paso = estado[user]["paso"]

    if paso == 1:
        # Guardar nombres y solicitar apellidos
        estado[user]["nombres"] = update.message.text.upper()
        estado[user]["paso"] = 2
        await update.message.reply_text("📝 Ahora ingresa tus APELLIDOS:")

    elif paso == 2:
        # Guardar apellidos y solicitar correo
        estado[user]["apellidos"] = update.message.text.upper()
        estado[user]["paso"] = 3
        await update.message.reply_text("✉ Ingresa tu correo:")

    elif paso == 3:
        # Guardar correo y solicitar contraseña
        estado[user]["correo"] = update.message.text
        estado[user]["paso"] = 4
        await update.message.reply_text("🔑 Crea una contraseña:")

    elif paso == 4:
        # Registrar usuario
        password = update.message.text
        nombres = estado[user]["nombres"]
        apellidos = estado[user]["apellidos"]
        correo = estado[user]["correo"]
        
        # Llamar a lógica de BD
        success = db.registrar_usuario(user, nombres, apellidos, correo, password)

        estado.pop(user)
        
        if success:
            await update.message.reply_text("🎉 Registro completado.")
            return await mostrar_menu_principal(update, context)
        else:
            await update.message.reply_text("⚠️ Error: Ya estás registrado o el correo ya existe. Intenta iniciar sesión.")
            await cmd_inicio(update, context)


async def procesar_texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handler unificado de mensajes de texto
    Redirige al procesador correcto según el modo del usuario
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    user = update.effective_user.id
    if user not in estado:
        return

    modo = estado[user]["modo"]
    if modo == "login":
        await procesar_login(update, context)
    elif modo == "register":
        await procesar_registro(update, context)
