"""
Módulo de operaciones de documentos en la base de datos
"""

from .conexion import obtener_conexion


def obtener_documentos_fase(fase_id: int):
    """
    Obtiene todos los documentos descargables asociados a una fase
    
    Args:
        fase_id: ID de la fase
        
    Returns:
        Lista de diccionarios con datos de documentos (nombre, ruta, tipo)
    """
    conn = obtener_conexion()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT nombre, ruta, tipo FROM documentos WHERE fase_id=%s AND tipo='descargable'",
        (fase_id,)
    )
    docs = cursor.fetchall()
    conn.close()
    return docs
