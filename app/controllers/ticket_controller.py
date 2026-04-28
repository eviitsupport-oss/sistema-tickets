from app.models.ticket_model import *

def dashboard():
    return dashboard_data()

def crear(titulo, empleado):
    crear_ticket(titulo, empleado)

def listar():
    return obtener_tickets()

def estado(id, estado):
    cambiar_estado(id, estado)

def ver(id):
    return obtener_ticket(id)