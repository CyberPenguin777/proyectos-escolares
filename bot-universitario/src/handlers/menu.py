"""
Módulo de manejadores del menú principal
Maneja la navegación y callbacks del menú
"""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes
import database as db
from .fases import mostrar_fase


def obtener_teclado_menu_principal():
    """
    Genera el teclado inline del menú principal
    
    Returns:
        Lista de listas de InlineKeyboardButton
    """
    return [
        [InlineKeyboardButton("Servicio Social", callback_data="proc_1")],
        [InlineKeyboardButton("Residencia Profesional", callback_data="proc_2")],
        [InlineKeyboardButton("Titulación", callback_data="tit")],
        [InlineKeyboardButton("Cerrar Sesión", callback_data="logout")],
    ]


async def mostrar_menu_principal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Muestra el menú principal del bot
    Soporta tanto mensaje directo como callback
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    keyboard = obtener_teclado_menu_principal()
    
    # Soporta tanto mensaje directo como callback
    if update.message:
        await update.message.reply_text(
            "📌 Menú principal — selecciona un proceso:",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )
    elif update.callback_query:
        await update.callback_query.edit_message_text(
            "📌 Menú principal — selecciona un proceso:",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )


async def callback_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Maneja los callbacks del menú principal
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    query = update.callback_query
    await query.answer()
    chat_id = query.message.chat_id
    user_telegram_id = query.from_user.id

    # Obtener usuario_id de la BD
    usuario_id = db.obtener_id_usuario_por_telegram(user_telegram_id)

    opc = query.data

    # Cerrar sesión
    if opc == "logout":
        await query.edit_message_text("👋 Sesión cerrada. Usa /start para iniciar de nuevo.")
        return

    # Servicio Social (proceso_id = 1)
    if opc == "proc_1":
        if not usuario_id:
            await query.edit_message_text("❗ Debes registrarte/iniciar sesión con /start.")
            return
        await query.edit_message_text("📘 Servicio Social — mostrando fases una por una…")
        await mostrar_fase(context, chat_id, proceso_id=1, usuario_id=usuario_id)
        return

    # Residencia Profesional (proceso_id = 2)
    if opc == "proc_2":
        if not usuario_id:
            await query.edit_message_text("❗ Debes registrarte/iniciar sesión con /start.")
            return
        await query.edit_message_text("🏢 Residencia Profesional — mostrando fases una por una…")
        await mostrar_fase(context, chat_id, proceso_id=2, usuario_id=usuario_id)
        return

    # Volver al menú
    if opc == "back_menu":
        await mostrar_menu_principal(update, context)
        return

    # Titulación: solo opciones informativas
    if opc == "tit":
        opciones = (
            "🎓 Titulación\n"
            "- Estancia\n"
            "- Residencia profesional\n"
            "- Tesis\n"
            "- Emprendurismo\n"
            "- Proyecto de investigación desarrollo tecnológico\n"
            "- Proyecto integral de educación dual\n"
            "- EGEL (Examen general de egreso)\n\n"
            "📩 Solicitud de titulación con correo personal e institucional.\n"
            "📄 Constancia de no adeudo: se llena y Servicios Escolares recaba firmas."
        )
        keyboard = [[InlineKeyboardButton("🔙 Volver al Menú", callback_data="back_menu")]]
        await query.edit_message_text(opciones, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))
        return
