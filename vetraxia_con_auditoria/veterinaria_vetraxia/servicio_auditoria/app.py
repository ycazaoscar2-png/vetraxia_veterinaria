"""Aplicación Flask: guarda usuarios y la AUDITORÍA de VETRAXIA en MySQL con SQLAlchemy.

Ejecutar:  flask --app app run --debug      (o)      python app.py
"""
import hmac
import os

from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from sqlalchemy.exc import IntegrityError

from auditoria import registrar
from config import Config
from extensions import db
from models.auditoria_model import Auditoria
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
            registrar("PRACTICA7", "USUARIO_CREADO", usuario_email=email,
                      detalle=f"Usuario {nombre}", ip=request.remote_addr)
        except IntegrityError:
            db.session.rollback()  # deshace el intento fallido
            flash("Ese correo ya está registrado.", "error")
            registrar("PRACTICA7", "USUARIO_DUPLICADO", usuario_email=email,
                      detalle="Correo repetido", ip=request.remote_addr)
        return redirect(url_for("listar_usuarios"))

    @app.route("/api/usuarios")
    def api_usuarios():
        return jsonify([u.a_dict() for u in Usuario.query.order_by(Usuario.id).all()])

    # ---- AUDITORÍA: complementa a VETRAXIA --------------------------------------------

    # VETRAXIA envía aquí cada evento. Solo se acepta con el token secreto compartido.
    @app.route("/api/auditoria", methods=["POST"])
    def recibir_evento():
        esperado = os.getenv("AUDIT_TOKEN", "")
        recibido = request.headers.get("X-Audit-Token", "")
        if not esperado or not hmac.compare_digest(esperado, recibido):
            return jsonify({"error": "No autorizado"}), 401
        datos = request.get_json(silent=True) or {}
        origen = str(datos.get("origen") or "").strip()
        accion = str(datos.get("accion") or "").strip()
        if not origen or not accion:
            return jsonify({"error": "Faltan origen y accion"}), 400
        evento = registrar(
            origen, accion,
            usuario_email=datos.get("usuario_email"),
            usuario_id=datos.get("usuario_id"),
            rol=datos.get("rol"),
            detalle=datos.get("detalle"),
            ip=datos.get("ip"),
        )
        return jsonify({"ok": True, "id": evento.id}), 201

    # Página para ver la auditoría (últimos 200 eventos, con filtros)
    @app.route("/auditoria")
    def ver_auditoria():
        origen = request.args.get("origen", "").strip().upper()
        accion = request.args.get("accion", "").strip().upper()
        consulta = Auditoria.query
        if origen:
            consulta = consulta.filter_by(origen=origen)
        if accion:
            consulta = consulta.filter_by(accion=accion)
        eventos = consulta.order_by(Auditoria.id.desc()).limit(200).all()
        resumen = {o: n for o, n in db.session.query(Auditoria.origen, db.func.count(Auditoria.id))
                   .group_by(Auditoria.origen).all()}
        acciones = [a for (a,) in db.session.query(Auditoria.accion).distinct().order_by(Auditoria.accion).all()]
        return render_template("auditoria.html", eventos=eventos, resumen=resumen,
                               acciones=acciones, origen=origen, accion=accion)

    return app


app = crear_app()

if __name__ == "__main__":
    app.run(debug=True)
