from app.models.empleado_model import *

def listar_empleados():
    return obtener_empleados()

def guardar(id, nombre, a1, a2, cod_equipo):
    guardar_empleado(id, nombre, a1, a2, cod_equipo)

def eliminar(id):
    eliminar_empleado(id)