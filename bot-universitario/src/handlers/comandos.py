"""
Módulo de manejadores de comandos del bot
Maneja /start, /delete_my_account, /reset_progress
"""

from telegram import Update
from telegram.ext import ContextTypes
import database as db
from .menu import mostrar_menu_principal


async def cmd_inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Comando /start - Punto de entrada principal del bot
    Si el usuario ya está registrado, lo lleva directo al menú.
    Si no, muestra opciones de login/registro.
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    
    user_id = update.effective_user.id
    usuario_db_id = db.obtener_id_usuario_por_telegram(user_id)

    if usuario_db_id:
        # Usuario ya registrado - ir directo al menú
        await update.message.reply_text(f"👋 ¡Hola de nuevo! Ya has iniciado sesión.")
        await mostrar_menu_principal(update, context)
        return

    # Usuario nuevo - mostrar opciones
    keyboard = [
        [InlineKeyboardButton("Iniciar Sesión", callback_data="login")],
        [InlineKeyboardButton("Registrarse", callback_data="register")],
    ]
    await update.message.reply_text(
        "👋 Bienvenido a UniBot. Selecciona una opción:",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def cmd_eliminar_cuenta(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Comando /delete_my_account - Elimina la cuenta del usuario y todo su progreso
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    user_id = update.effective_user.id
    if db.eliminar_usuario(user_id):
        await update.message.reply_text("🗑 Tu cuenta y tu progreso han sido eliminados de la base de datos.")
        # Limpiar estado en memoria si existe
        from .autenticacion import estado
        if user_id in estado:
            estado.pop(user_id)
    else:
        await update.message.reply_text("⚠️ No se encontró una cuenta vinculada a este Telegram.")


async def cmd_reiniciar_progreso(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Comando /reset_progress - Reinicia el progreso del usuario sin eliminar su cuenta
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    user_id = update.effective_user.id
    if db.reiniciar_avance(user_id):
        await update.message.reply_text("🔄 Tu progreso ha sido reiniciado. Puedes empezar de nuevo.")
    else:
        await update.message.reply_text("⚠️ No se encontró una cuenta vinculada a este Telegram.")
