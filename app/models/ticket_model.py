from app.models.conexion import conectar

def dashboard_data():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT COUNT(*) AS total FROM tickets")
    total = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM tickets WHERE estado='Abierto'")
    abiertos = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM tickets WHERE estado='Pendiente'")
    pendientes = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM tickets WHERE estado='Resuelto'")
    resueltos = cursor.fetchone()["total"]

    cursor.execute("""
SELECT t.id, t.titulo,
sol.nombre AS solicitante,
COALESCE(ag.nombre, sol.cod_equipo, 'Sin asignar') AS agente,
t.estado, t.fecha
FROM tickets t
INNER JOIN empleados sol ON t.id_pers_empleado = sol.id
LEFT JOIN tickets_asignaciones ta ON ta.id_ticket = t.id
LEFT JOIN empleados ag ON ta.id_agente = ag.id
ORDER BY t.fecha DESC
""")
    tickets = cursor.fetchall()

    cursor.execute("""
    SELECT * FROM notificaciones
    WHERE leido = 0
    ORDER BY fecha DESC
    """)
    notificaciones = cursor.fetchall()

    conexion.close()

    return total, abiertos, pendientes, resueltos, tickets, notificaciones


def crear_ticket(titulo, empleado):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    INSERT INTO tickets (fecha, titulo, id_tipo, id_pers_empleado, estado)
    VALUES (NOW(), %s, 1, %s, 'Pendiente')
    """, (titulo, empleado))

    cursor.execute("""
    INSERT INTO notificaciones (mensaje)
    VALUES (%s)
    """, (f"Nuevo ticket creado: {titulo}",))

    conexion.commit()
    conexion.close()


def obtener_tickets():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT t.id, t.titulo, sol.nombre AS solicitante,
    t.estado, t.fecha
    FROM tickets t
    INNER JOIN empleados sol ON t.id_pers_empleado = sol.id
    ORDER BY t.fecha DESC
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos


def cambiar_estado(id, estado):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("UPDATE tickets SET estado=%s WHERE id=%s",(estado, id))

    cursor.execute("SELECT titulo FROM tickets WHERE id=%s",(id,))
    ticket = cursor.fetchone()

    if estado == "Resuelto":
        cursor.execute("""
        INSERT INTO notificaciones(mensaje)
        VALUES(%s)
        """,(f"Tu ticket '{ticket['titulo']}' fue resuelto",))

    conexion.commit()
    conexion.close()


def obtener_ticket(id):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT t.id, t.titulo, t.estado, t.fecha,
    e.nombre, e.apellido1, e.apellido2
    FROM tickets t
    INNER JOIN empleados e ON t.id_pers_empleado = e.id
    WHERE t.id=%s
    """,(id,))

    ticket = cursor.fetchone()
    conexion.close()
    return ticket