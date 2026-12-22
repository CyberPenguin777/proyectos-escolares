"""
Módulo de manejadores de fases
Maneja mostrar fases, marcarlas como completadas y descargar documentos
"""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes
import database as db
from utils.mensajes import enviar_texto


async def mostrar_fase(context: ContextTypes.DEFAULT_TYPE, chat_id: int, proceso_id: int, usuario_id: int):
    """
    Muestra la siguiente fase pendiente del usuario en un proceso
    
    Args:
        context: Contexto de la conversación
        chat_id: ID del chat de Telegram
        proceso_id: ID del proceso (1=Servicio Social, 2=Residencia, 3=Titulación)
        usuario_id: ID interno del usuario en la BD
    """
    fase = db.obtener_fase_actual(usuario_id, proceso_id)

    if fase:
        texto = f"📍 Siguiente fase\n➡ {fase['nombre']}"
        if fase['descripcion']:
            texto += f"\n📝 {fase['descripcion']}"
        
        # Obtener documentos si los hay
        documentos = db.obtener_documentos_fase(fase['id'])
        
        # Crear teclado con botón de completar y botones de descarga
        keyboard = []
        
        # Agregar botones de descarga de documentos
        if documentos:
            texto += "\n\n📂 Documentos disponibles:"
            for i, doc in enumerate(documentos):
                keyboard.append([InlineKeyboardButton(f"📄 {doc['nombre']}", callback_data=f"download_{fase['id']}_{i}")])
        
        # Botón de marcar como completada
        keyboard.append([InlineKeyboardButton("Marcar como completada ✅", callback_data=f"done_{fase['id']}")])
        
        await enviar_texto(context, chat_id, texto, reply_markup=InlineKeyboardMarkup(keyboard))
    else:
        # Usuario completó todas las fases - crear teclado inline del menú
        teclado_menu = [
            [InlineKeyboardButton("Servicio Social", callback_data="proc_1")],
            [InlineKeyboardButton("Residencia Profesional", callback_data="proc_2")],
            [InlineKeyboardButton("Titulación", callback_data="tit")],
            [InlineKeyboardButton("Cerrar Sesión", callback_data="logout")],
        ]
        
        await enviar_texto(context, chat_id, "🎉 ¡Has completado todas las fases de este proceso!")
        # Regresar al menú principal
        await enviar_texto(
            context,
            chat_id,
            "📌 Volviendo al menú principal:",
            reply_markup=InlineKeyboardMarkup(teclado_menu)
        )


async def marcar_completada(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Marca una fase como completada y muestra la siguiente
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    query = update.callback_query
    await query.answer()
    chat_id = query.message.chat_id
    user_telegram_id = query.from_user.id

    # Obtener IDs
    usuario_id = db.obtener_id_usuario_por_telegram(user_telegram_id)
    fase_id = int(query.data.split("_")[1])

    proceso_id = db.marcar_fase_completada(usuario_id, fase_id)

    if proceso_id:
        await query.edit_message_text("✅ Fase completada.")
        # Mostrar siguiente fase
        await mostrar_fase(context, chat_id, proceso_id=proceso_id, usuario_id=usuario_id)
    else:
        await query.edit_message_text("❌ Error al registrar avance.")


async def descargar_documento(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Envía un documento al usuario cuando presiona el botón de descarga
    
    Args:
        update: Objeto Update de Telegram
        context: Contexto de la conversación
    """
    query = update.callback_query
    await query.answer()
    
    # Parsear callback_data: "download_{fase_id}_{doc_index}"
    parts = query.data.split("_")
    fase_id = int(parts[1])
    doc_index = int(parts[2])
    
    # Obtener documentos de esta fase
    documentos = db.obtener_documentos_fase(fase_id)
    
    if doc_index < len(documentos):
        doc = documentos[doc_index]
        try:
            # Enviar el archivo
            with open(doc['ruta'], 'rb') as f:
                await context.bot.send_document(
                    chat_id=query.message.chat_id,
                    document=f,
                    filename=f"{doc['nombre']}.txt",
                    caption=f"📄 {doc['nombre']}"
                )
        except Exception as e:
            print(f"Error enviando documento: {e}")
            await query.message.reply_text(f"⚠️ Error al enviar el documento.")
    else:
        await query.message.reply_text("⚠️ Documento no encontrado.")
