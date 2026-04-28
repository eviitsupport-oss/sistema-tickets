from app.models.notificacion_model import ultima_notificacion

def obtener():
    return ultima_notificacion()