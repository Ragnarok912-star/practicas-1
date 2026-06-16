import mysql.connector
from mysql.connector import Error

def obtener_conexion():
    """Establece y retorna la conexión a la base de datos."""
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="okitedq",  # <-- Cambia esto
            database="midb"         # <-- Cambia esto
        )
        if conexion.is_connected():
            return conexion
    except Error as e:
        print(f"❌ Error al conectar a la base de datos: {e}")
        return None

# =====================================================================
# FUNCIONES GLOBALES PARA CONSULTAS (CRUD)
# =====================================================================

def ejecutar_consulta(sql: str, datos: tuple = None) -> list:
    """
    Función genérica para consultas de LECTURA (SELECT).
    Retorna una lista con las filas encontradas.
    """
    conexion = obtener_conexion()
    if conexion is None:
        return []
    
    cursor = conexion.cursor()
    resultados = []
    try:
        if datos:
            cursor.execute(sql, datos)
        else:
            cursor.execute(sql)
        resultados = cursor.fetchall()
    except Error as e:
        print(f"❌ Error en la consulta de lectura: {e}")
    finally:
        cursor.close()
        conexion.close()
    
    return resultados


def ejecutar_transaccion(sql: str, datos: tuple) -> bool:
    """
    Función genérica para operaciones de ESCRITURA (INSERT, UPDATE, DELETE).
    Retorna True si se guardó con éxito, False si hubo error.
    """
    conexion = obtener_conexion()
    if conexion is None:
        return False
    
    cursor = conexion.cursor()
    exito = False
    try:
        cursor.execute(sql, datos)
        conexion.commit()  # <-- Guarda los cambios físicamente en la BD
        exito = True
    except Error as e:
        print(f"❌ Error en la transacción de escritura: {e}")
        conexion.rollback()  # <-- Cancela si algo falla para no corromper datos
    finally:
        cursor.close()
        conexion.close()
    
    return exito
