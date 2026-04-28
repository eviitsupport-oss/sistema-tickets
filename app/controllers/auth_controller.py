from app.models.usuario_model import login

def validar(usuario, password):
    return login(usuario, password)