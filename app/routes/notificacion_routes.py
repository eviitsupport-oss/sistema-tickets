from flask import Blueprint, jsonify
from app.controllers.notificacion_controller import obtener

noti_bp = Blueprint("noti", __name__)

@noti_bp.route("/ver_notificaciones")
def ver():
    noti = obtener()
    return jsonify({"mensaje": noti["mensaje"] if noti else None})