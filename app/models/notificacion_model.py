from app.models.conexion import conectar

def ultima_notificacion():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT mensaje FROM notificaciones
    WHERE leido = 0
    ORDER BY fecha DESC
    LIMIT 1
    """)

    noti = cursor.fetchone()
    conexion.close()
    return noti