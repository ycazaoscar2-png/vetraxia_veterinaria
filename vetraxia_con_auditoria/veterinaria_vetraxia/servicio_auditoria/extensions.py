"""Objeto db de SQLAlchemy, creado aparte para que app.py y los modelos
puedan importarlo sin importarse entre sí (evita la importación circular)."""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
