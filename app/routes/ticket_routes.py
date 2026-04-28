from flask import Blueprint, render_template, request, redirect, session
from app.controllers.ticket_controller import dashboard, crear, listar, cambiar_estado, ver
from app.controllers.empleado_controller import listar_empleados

ticket_bp = Blueprint("ticket", __name__)

@ticket_bp.route("/")
def inicio():
    if "usuario" not in session:
        return redirect("/crear_ticket")
    if session["rol"] == "usuario":
        return redirect("/crear_ticket")

    total, abiertos, pendientes, resueltos, tickets, notificaciones = dashboard()
    return render_template(
        "index.html",
        total=total,
        abiertos=abiertos,
        pendientes=pendientes,
        resueltos=resueltos,
        tickets=tickets,
        notificaciones=notificaciones
    )

@ticket_bp.route("/crear_ticket", methods=["GET", "POST"])
def crear_ticket_view():
    if request.method == "POST":
        titulo   = request.form.get("titulo", "").strip()
        empleado = request.form.get("empleado", "").strip()

        if titulo and empleado:
            crear(titulo, empleado)

        return redirect("/crear_ticket")

    empleados = listar_empleados()

    try:
        equipos = sorted(list({ e["cod_equipo"] for e in empleados if e["cod_equipo"] }))
    except (TypeError, KeyError):
        equipos = sorted(list({ e[4] for e in empleados if e[4] }))

    return render_template("crear_ticket.html", empleados=empleados, equipos=equipos)

@ticket_bp.route("/entrada_tickets")
def entrada():
    if "usuario" not in session:
        return redirect("/login")
    if session["rol"] != "admin":
        return redirect("/crear_ticket")
    tickets = listar()
    return render_template("entrada_tickets.html", tickets=tickets)

@ticket_bp.route("/cambiar_estado/<int:id>/<estado>")
def cambiar(id, estado):
    if "usuario" not in session:
        return redirect("/login")
    if session["rol"] != "admin":
        return redirect("/crear_ticket")
    cambiar_estado(id, estado)
    return redirect("/entrada_tickets")

@ticket_bp.route("/ver_ticket/<int:id>")
def ver_ticket_view(id):
    if "usuario" not in session:
        return redirect("/login")
    if session["rol"] != "admin":
        return redirect("/crear_ticket")
    ticket = ver(id)
    return render_template("ver_ticket.html", ticket=ticket)
