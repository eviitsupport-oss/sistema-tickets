from flask import Blueprint, render_template, request, redirect, session
from app.controllers.auth_controller import validar

auth_bp = Blueprint("auth", __name__)

# =========================
# LOGIN
# =========================
@auth_bp.route("/login", methods=["GET","POST"])
def login_view():

    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        user = validar(usuario, password)

        if user:
            session.clear()  # 🔥 importante
            session["usuario"] = user["usuario"]
            session["rol"] = user["rol"]

            if user["rol"] == "admin":
                return redirect("/")
            else:
                return redirect("/crear_ticket")
        else:
            return "Usuario o contraseña incorrectos"

    return render_template("login.html")


# =========================
# LOGOUT
# =========================
@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/login")