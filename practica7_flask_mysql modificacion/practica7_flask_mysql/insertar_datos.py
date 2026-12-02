"""PASO 6. Insertar datos desde Python (sin usar la web).

Ejecutar:  python insertar_datos.py
"""
from app import app
from extensions import db
from models.usuario_model import Usuario

with app.app_context():
    if Usuario.query.filter_by(email="juan@email.com").first():
        print("El usuario Juan ya existe; no se inserta otra vez.")
    else:
        nuevo_usuario = Usuario("Juan", "juan@email.com")
        db.session.add(nuevo_usuario)   # prepara el INSERT
        db.session.commit()             # lo ejecuta y confirma
        print("Usuario insertado con id", nuevo_usuario.id)
