"""
Módulo de utilidades de mensajería
Funciones auxiliares para enviar mensajes
"""

from telegram.ext import ContextTypes


async def enviar_texto(context: ContextTypes.DEFAULT_TYPE, chat_id: int, texto: str, reply_markup=None):
    """
    Envía un mensaje de texto al usuario
    
    Args:
        context: Contexto de la conversación
        chat_id: ID del chat de Telegram
        texto: Texto del mensaje
        reply_markup: Teclado inline opcional
    """
    await context.bot.send_message(
        chat_id=chat_id,
        text=texto,
        parse_mode="Markdown",
        reply_markup=reply_markup
    )
