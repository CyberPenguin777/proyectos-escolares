"""
Módulo de manejadores (handlers) del bot de Telegram
Contiene todos los handlers para comandos, callbacks y mensajes
"""

from .comandos import cmd_inicio, cmd_eliminar_cuenta, cmd_reiniciar_progreso
from .autenticacion import (
    solicitar_login,
    procesar_login,
    solicitar_registro,
    procesar_registro,
    procesar_texto
)
from .menu import (
    obtener_teclado_menu_principal,
    mostrar_menu_principal,
    callback_menu
)
from .fases import mostrar_fase, marcar_completada, descargar_documento

__all__ = [
    'cmd_inicio',
    'cmd_eliminar_cuenta',
    'cmd_reiniciar_progreso',
    'solicitar_login',
    'procesar_login',
    'solicitar_registro',
    'procesar_registro',
    'procesar_texto',
    'obtener_teclado_menu_principal',
    'mostrar_menu_principal',
    'callback_menu',
    'mostrar_fase',
    'marcar_completada',
    'descargar_documento'
]
