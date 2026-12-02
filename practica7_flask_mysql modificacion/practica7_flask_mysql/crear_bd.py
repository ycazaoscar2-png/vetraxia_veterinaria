"""PASO 5. Crear las tablas en MySQL a partir de los modelos.

Ejecutar:  python crear_bd.py
create_all() crea las tablas que no existan; si ya existen, no las toca.
"""
from app import app
from extensions import db
import models  # noqa: F401  (importa los modelos para que SQLAlchemy los conozca)

with app.app_context():
    db.create_all()
    print("Tablas disponibles:", ", ".join(db.metadata.tables))
