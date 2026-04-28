from flask import Flask

def create_app():

    app = Flask(__name__)
    app.secret_key = "sistema_tickets"

    from app.routes.auth_routes import auth_bp
    from app.routes.ticket_routes import ticket_bp
    from app.routes.empleado_routes import empleado_bp  # 🔥 FALTA ESTE

    app.register_blueprint(auth_bp)
    app.register_blueprint(ticket_bp)
    app.register_blueprint(empleado_bp)  # 🔥 FALTA ESTE

    return app