"""
Módulo de base de datos para UniBot
Contiene todas las operaciones relacionadas con MySQL
"""

from .conexion import obtener_conexion
from .usuarios import (
    obtener_id_usuario_por_telegram,
    verificar_usuario,
    registrar_usuario,
    eliminar_usuario,
    reiniciar_avance
)
from .fases import (
    obtener_fase_actual,
    marcar_fase_completada
)
from .documentos import obtener_documentos_fase
from .inicializacion import inicializar_base_datos

__all__ = [
    'obtener_conexion',
    'obtener_id_usuario_por_telegram',
    'verificar_usuario',
    'registrar_usuario',
    'eliminar_usuario',
    'reiniciar_avance',
    'obtener_fase_actual',
    'marcar_fase_completada',
    'obtener_documentos_fase',
    'inicializar_base_datos'
]
