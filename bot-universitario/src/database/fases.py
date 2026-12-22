"""
Módulo de operaciones de fases y avance en la base de datos
"""

from .conexion import obtener_conexion


def obtener_fase_actual(usuario_id: int, proceso_id: int):
    """
    Obtiene la siguiente fase pendiente del usuario en un proceso específico
    
    Args:
        usuario_id: ID interno del usuario
        proceso_id: ID del proceso (1=Servicio Social, 2=Residencia, 3=Titulación)
        
    Returns:
        Diccionario con datos de la fase (id, nombre, descripcion) o None si ya completó todas
    """
    conn = obtener_conexion()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT f.id, f.nombre, f.descripcion
        FROM fases f
        LEFT JOIN avance a ON a.fase_id = f.id AND a.usuario_id = %s
        WHERE f.proceso_id = %s AND (a.completado IS NULL OR a.completado = 0)
        ORDER BY f.orden ASC
        LIMIT 1
    """, (usuario_id, proceso_id))
    fase = cursor.fetchone()
    conn.close()
    return fase


def marcar_fase_completada(usuario_id: int, fase_id: int):
    """
    Marca una fase como completada para un usuario
    
    Args:
        usuario_id: ID interno del usuario
        fase_id: ID de la fase a marcar como completada
        
    Returns:
        ID del proceso al que pertenece la fase, o None si hubo error
    """
    conn = obtener_conexion()
    cursor = conn.cursor()

    # Obtener proceso_id de la fase
    cursor.execute("SELECT proceso_id FROM fases WHERE id=%s", (fase_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return None
    
    proceso_id = row[0]

    # Insertar o actualizar el registro de avance
    cursor.execute("""
        INSERT INTO avance (usuario_id, proceso_id, fase_id, completado)
        VALUES (%s, %s, %s, 1)
        ON DUPLICATE KEY UPDATE completado=1
    """, (usuario_id, proceso_id, fase_id))
    conn.commit()
    conn.close()
    
    return proceso_id
