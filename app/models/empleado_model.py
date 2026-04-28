from app.models.conexion import conectar

def obtener_empleados():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM empleados")
    datos = cursor.fetchall()
    conexion.close()
    return datos

def guardar_empleado(id, nombre, apellido1, apellido2, cod_equipo):
    conexion = conectar()
    cursor = conexion.cursor()

    if id == "":
        cursor.execute("""
        INSERT INTO empleados(nombre, apellido1, apellido2, cod_equipo)
        VALUES(%s, %s, %s, %s)
        """, (nombre, apellido1, apellido2, cod_equipo))
    else:
        cursor.execute("""
        UPDATE empleados
        SET nombre=%s, apellido1=%s, apellido2=%s, cod_equipo=%s
        WHERE id=%s
        """, (nombre, apellido1, apellido2, cod_equipo, id))

    conexion.commit()
    conexion.close()

def eliminar_empleado(id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM tickets WHERE id_pers_empleado=%s", (id,))
    cursor.execute("DELETE FROM empleados WHERE id=%s", (id,))
    conexion.commit()
    conexion.close()