"""
Módulo de inicialización de la base de datos
Verifica si la BD existe y la crea automáticamente si es necesario
"""

import mysql.connector
from src.config import DB_CONFIG
import os

# Ruta al archivo placeholder para documentos
RUTA_DOC_PLACEHOLDER = "docs/aviso.txt"


def inicializar_base_datos():
    """
    Verifica si la base de datos 'unibot' existe.
    Si no existe, la crea junto con todas las tablas y datos iniciales.
    Si ya existe, no hace nada.
    """
    # Conectar sin especificar base de datos
    config_sin_bd = DB_CONFIG.copy()
    nombre_bd = config_sin_bd.pop('database', 'unibot')
    
    try:
        conn = mysql.connector.connect(**config_sin_bd)
        cursor = conn.cursor()
        
        # Verificar si la base de datos existe
        cursor.execute("SHOW DATABASES LIKE %s", (nombre_bd,))
        existe = cursor.fetchone()
        
        if existe:
            print(f"[OK] Base de datos '{nombre_bd}' ya existe.")
            cursor.close()
            conn.close()
            return
        
        print(f"[INFO] Base de datos '{nombre_bd}' no existe. Creando...")
        
        # Leer y ejecutar database.sql
        archivo_sql = os.path.join(os.path.dirname(__file__), '..', '..', 'database.sql')
        with open(archivo_sql, 'r', encoding='utf-8') as f:
            script_sql = f.read()
        
        # Ejecutar cada statement
        sentencias = script_sql.split(';')
        for query in sentencias:
            query = query.strip()
            if not query:
                continue
            try:
                cursor.execute(query)
            except mysql.connector.Error as err:
                print(f"[WARN] Error ejecutando query: {err}")
        
        conn.commit()
        print(f"[OK] Base de datos '{nombre_bd}' creada exitosamente.")
        
        # Poblar tabla de documentos
        _poblar_documentos(cursor, conn)
        
        cursor.close()
        conn.close()
        
    except mysql.connector.Error as err:
        print(f"[ERROR] Error de conexion: {err}")
        raise


def _poblar_documentos(cursor, conn):
    """
    Pobla la tabla documentos con archivos placeholder
    
    Args:
        cursor: Cursor de MySQL activo
        conn: Conexión de MySQL activa
    """
    print("[INFO] Poblando tabla documentos...")
    
    # 1. Crear usuario admin si no existe (necesario para foreign key)
    cursor.execute("USE unibot")
    cursor.execute("SELECT id FROM usuarios WHERE id=1")
    if not cursor.fetchone():
        cursor.execute("""
            INSERT INTO usuarios (id, telegram_id, nombres, apellidos, correo, password, rol)
            VALUES (1, 0, 'ADMIN', 'SYSTEM', 'admin@unibot.com', 'hashed_pass', 'admin')
        """)
        conn.commit()
    
    # Helper para obtener fase_id
    def obtener_fase_id(proc_id, orden):
        cursor.execute("SELECT id FROM fases WHERE proceso_id=%s AND orden=%s", (proc_id, orden))
        res = cursor.fetchone()
        return res[0] if res else None
    
    # Documentos a insertar (proceso_id, orden_fase, nombre_documento)
    documentos_a_agregar = [
        # Servicio Social
        (1, 4, "Formato Pre-registro"),
        (1, 5, "Solicitud Servicio Social"),
        (1, 6, "Carta Compromiso"),
        (1, 7, "Formatos Inicio"),
        (1, 8, "Formato Reporte Bimestral"),
        (1, 9, "Formato Evaluación Final"),
        # Residencia
        (2, 3, "Formato Anteproyecto"),
        (2, 4, "Guía Informe Técnico"),
        # Titulación
        (3, 8, "Solicitud Titulación"),
        (3, 9, "Constancia No Adeudo")
    ]
    
    contador_insertados = 0
    for proc_id, orden, nombre in documentos_a_agregar:
        fase_id = obtener_fase_id(proc_id, orden)
        if fase_id:
            cursor.execute("""
                INSERT INTO documentos (usuario_id, proceso_id, fase_id, nombre, ruta, tipo)
                VALUES (1, %s, %s, %s, %s, 'descargable')
            """, (proc_id, fase_id, nombre, RUTA_DOC_PLACEHOLDER))
            contador_insertados += 1
    
    conn.commit()
    print(f"[OK] {contador_insertados} documentos insertados.")


if __name__ == "__main__":
    inicializar_base_datos()
