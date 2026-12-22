"""
Módulo de conexión a la base de datos MySQL
"""

import mysql.connector
from src.config import DB_CONFIG


def obtener_conexion():
    """
    Establece y retorna una conexión a la base de datos MySQL
    
    Returns:
        mysql.connector.connection.MySQLConnection: Conexión activa a la BD
    """
    return mysql.connector.connect(**DB_CONFIG)
