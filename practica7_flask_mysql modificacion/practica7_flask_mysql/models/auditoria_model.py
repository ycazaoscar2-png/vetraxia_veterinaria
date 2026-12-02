"""Modelo de auditoría: cada fila es un evento (quién, qué, cuándo y desde dónde).

Lo escriben las dos aplicaciones:
  origen = VETRAXIA   -> eventos que VETRAXIA envía por HTTP (inicios de sesión, citas, cambios...)
  origen = PRACTICA7  -> eventos de esta misma aplicación (usuarios creados)
"""
from datetime import datetime

from extensions import db


class Auditoria(db.Model):
    __tablename__ = "auditoria"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.now, index=True)
    origen = db.Column(db.String(20), nullable=False, index=True)
    accion = db.Column(db.String(40), nullable=False, index=True)
    usuario_email = db.Column(db.String(100))
    usuario_id = db.Column(db.Integer)  # id del usuario en el sistema de origen
    rol = db.Column(db.String(20))
    detalle = db.Column(db.String(255))
    ip = db.Column(db.String(45))

    def a_dict(self):
        return {
            "id": self.id,
            "fecha": self.fecha.isoformat(timespec="seconds"),
            "origen": self.origen,
            "accion": self.accion,
            "usuario_email": self.usuario_email,
            "usuario_id": self.usuario_id,
            "rol": self.rol,
            "detalle": self.detalle,
            "ip": self.ip,
        }

    def __repr__(self):
        return f"<Auditoria {self.id} {self.origen} {self.accion}>"
