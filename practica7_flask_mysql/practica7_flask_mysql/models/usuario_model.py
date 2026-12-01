"""PASO 4. Modelo de datos: la clase Usuario representa la tabla `usuarios`.

Clase  -> tabla
Atributo db.Column -> columna
Objeto Usuario(...) -> fila de la tabla
"""
from extensions import db


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)

    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

    def a_dict(self):
        return {"id": self.id, "nombre": self.nombre, "email": self.email}

    def __repr__(self):
        return f"<Usuario {self.id} {self.nombre}>"
