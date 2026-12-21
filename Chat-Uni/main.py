"""
UniBot - Bot de Telegram para gestión de trámites universitarios
Punto de entrada principal de la aplicación
"""

from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from src.config import TOKEN
import src.database as db
import src.handlers as handlers


def main():
    """
    Función principal que configura e inicia el bot
    """
    # Verificar que existe el TOKEN
    if not TOKEN:
        print("Error: TOKEN no encontrado en variables de entorno.")
        return

    # Crear aplicación del bot
    app = ApplicationBuilder().token(TOKEN).build()

    # ===== REGISTRAR HANDLERS =====
    
    # Comandos
    app.add_handler(CommandHandler("start", handlers.cmd_inicio))
    app.add_handler(CommandHandler("delete_my_account", handlers.cmd_eliminar_cuenta))
    app.add_handler(CommandHandler("reset_progress", handlers.cmd_reiniciar_progreso))
    
    # Callbacks de autenticación
    app.add_handler(CallbackQueryHandler(handlers.solicitar_login, pattern="^login$"))
    app.add_handler(CallbackQueryHandler(handlers.solicitar_registro, pattern="^register$"))
    
    # Handler de texto (para login/registro)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handlers.procesar_texto))

    # Callbacks del menú
    app.add_handler(CallbackQueryHandler(
        handlers.callback_menu,
        pattern="^(proc_1|proc_2|tit|logout|back_menu)$"
    ))

    # Callbacks de fases
    app.add_handler(CallbackQueryHandler(handlers.marcar_completada, pattern="^done_\\d+$"))
    
    # Callbacks de descarga de documentos
    app.add_handler(CallbackQueryHandler(handlers.descargar_documento, pattern="^download_\\d+_\\d+$"))

    # Iniciar el bot
    print("Bot iniciado...")
    app.run_polling()


if __name__ == "__main__":
    # Inicializar base de datos si no existe
    try:
        db.inicializar_base_datos()
    except Exception as e:
        print(f"[WARN] Error al inicializar base de datos: {e}")
        print("El bot continuara, pero puede fallar si la BD no existe.")
    
    # Iniciar bot
    main()