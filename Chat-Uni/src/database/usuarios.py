"""
Módulo de operaciones de usuarios en la base de datos
"""

import mysql.connector
import bcrypt
from .conexion import obtener_conexion


def obtener_id_usuario_por_telegram(telegram_id: int) -> int | None:
    """
    Obtiene el ID interno del usuario a partir de su ID de Telegram
    
    Args:
        telegram_id: ID único del usuario en Telegram
        
    Returns:
        ID interno del usuario en la BD, o None si no existe
    """
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM usuarios WHERE telegram_id=%s", (telegram_id,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None


def verificar_usuario(correo: str, password: str):
    """
    Verifica las credenciales de un usuario
    
    Args:
        correo: Correo electrónico del usuario
        password: Contraseña en texto plano
        
    Returns:
        Diccionario con datos del usuario si las credenciales son correctas, None en caso contrario
    """
    conn = obtener_conexion()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE correo=%s", (correo,))
    usuario = cursor.fetchone()
    conn.close()

    # Verificar contraseña hasheada
    if usuario and bcrypt.checkpw(password.encode('utf-8'), usuario['password'].encode('utf-8')):
        return usuario
    return None


def registrar_usuario(telegram_id: int, nombres: str, apellidos: str, correo: str, password: str):
    """
    Registra un nuevo usuario en la base de datos
    
    Args:
        telegram_id: ID único del usuario en Telegram
        nombres: Nombres del usuario
        apellidos: Apellidos del usuario
        correo: Correo electrónico
        password: Contraseña en texto plano (se hasheará)
        
    Returns:
        True si el registro fue exitoso, False si el usuario ya existe
    """
    # Hashear la contraseña
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    conn = obtener_conexion()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO usuarios (telegram_id, nombres, apellidos, correo, password, rol) VALUES (%s,%s,%s,%s,%s,'alumno')",
            (telegram_id, nombres.upper(), apellidos.upper(), correo, hashed_password)
        )
        conn.commit()
        success = True
    except mysql.connector.errors.IntegrityError:
        # El usuario ya existe (telegram_id o correo duplicado)
        success = False
    finally:
        conn.close()
    
    return success


def eliminar_usuario(telegram_id: int):
    """
    Elimina un usuario y todos sus datos relacionados
    
    Args:
        telegram_id: ID único del usuario en Telegram
        
    Returns:
        True si se eliminó correctamente, False si el usuario no existe
    """
    conn = obtener_conexion()
    cursor = conn.cursor()
    
    # 1. Obtener ID interno
    cursor.execute("SELECT id FROM usuarios WHERE telegram_id=%s", (telegram_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return False
        
    usuario_id = row[0]
    
    # 2. Eliminar registros hijos (avance, documentos)
    cursor.execute("DELETE FROM avance WHERE usuario_id=%s", (usuario_id,))
    cursor.execute("DELETE FROM documentos WHERE usuario_id=%s", (usuario_id,))
    
    # 3. Eliminar usuario
    cursor.execute("DELETE FROM usuarios WHERE id=%s", (usuario_id,))
    
    conn.commit()
    conn.close()
    return True


def reiniciar_avance(telegram_id: int):
    """
    Elimina todo el avance del usuario sin borrar su cuenta
    
    Args:
        telegram_id: ID único del usuario en Telegram
        
    Returns:
        True si se reinició correctamente, False si el usuario no existe
    """
    conn = obtener_conexion()
    cursor = conn.cursor()
    
    # Obtener ID interno
    cursor.execute("SELECT id FROM usuarios WHERE telegram_id=%s", (telegram_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return False
        
    usuario_id = row[0]
    
    # Eliminar solo el avance
    cursor.execute("DELETE FROM avance WHERE usuario_id=%s", (usuario_id,))
    
    conn.commit()
    conn.close()
    return True
