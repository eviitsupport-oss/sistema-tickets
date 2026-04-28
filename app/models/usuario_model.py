from app.models.conexion import conectar

def login(usuario, password):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT * FROM usuarios 
    WHERE usuario=%s AND password=%s
    """, (usuario, password))

    user = cursor.fetchone()
    conexion.close()

    return user