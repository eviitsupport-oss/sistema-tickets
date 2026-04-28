from flask import Blueprint, render_template, request, redirect, session
from app.controllers.empleado_controller import guardar, listar_empleados, eliminar

empleado_bp = Blueprint("empleado", __name__)

@empleado_bp.route("/empleado")
def empleado_view():
    if "usuario" not in session:
        return redirect("/login")
    if session["rol"] == "usuario":
        return redirect("/crear_ticket")
    return render_template("empleado.html", empleados=listar_empleados())

@empleado_bp.route("/guardar_empleado", methods=["POST"])
def guardar_empleado_view():
    if "usuario" not in session or session["rol"] != "admin":
        return redirect("/crear_ticket")
    guardar(
        request.form.get("id", ""),
        request.form["nombre"],
        request.form["apellido1"],
        request.form["apellido2"],
        request.form.get("cod_equipo", "")
    )
    return redirect("/empleado")

@empleado_bp.route("/eliminar_empleado/<int:id>")
def eliminar_empleado_view(id):
    if "usuario" not in session or session["rol"] != "admin":
        return redirect("/crear_ticket")
    eliminar(id)
    return redirect("/empleado")