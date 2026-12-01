"""Aplicación Flask: muestra y guarda usuarios en MySQL usando SQLAlchemy.

Ejecutar:  flask --app app run --debug      (o)      python app.py
"""
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from sqlalchemy.exc import IntegrityError

from config import Config
from extensions import db
from models.usuario_model import Usuario


def crear_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)  # enlaza SQLAlchemy con esta aplicación

    @app.route("/")
    def inicio():
        return redirect(url_for("listar_usuarios"))

    # PASO 7 (en la web): consultar -> SELECT * FROM usuarios
    @app.route("/usuarios")
    def listar_usuarios():
        usuarios = Usuario.query.order_by(Usuario.id).all()
        return render_template("usuarios.html", usuarios=usuarios)

    # PASO 6 (en la web): insertar -> INSERT INTO usuarios ...
    @app.route("/usuarios", methods=["POST"])
    def crear_usuario():
        nombre = request.form.get("nombre", "").strip()
        email = request.form.get("email", "").strip().lower()
        if not nombre or "@" not in email:
            flash("Escribe un nombre y un correo válido.", "error")
            return redirect(url_for("listar_usuarios"))
        db.session.add(Usuario(nombre, email))
        try:
            db.session.commit()  # aquí se guarda de verdad en MySQL
            flash(f"Usuario {nombre} guardado.", "ok")
        except IntegrityError:
            db.session.rollback()  # deshace el intento fallido
            flash("Ese correo ya está registrado.", "error")
        return redirect(url_for("listar_usuarios"))

    @app.route("/api/usuarios")
    def api_usuarios():
        return jsonify([u.a_dict() for u in Usuario.query.order_by(Usuario.id).all()])

    return app


app = crear_app()

if __name__ == "__main__":
    app.run(debug=True)
