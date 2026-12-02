"""Función para guardar un evento de auditoría en MySQL (INSERT INTO auditoria ...)."""
from extensions import db
from models.auditoria_model import Auditoria

LIMITES = {"origen": 20, "accion": 40, "usuario_email": 100, "rol": 20, "detalle": 255, "ip": 45}


def _texto(valor, limite):
    if valor is None:
        return None
    valor = str(valor).strip()
    return valor[:limite] or None


def registrar(origen, accion, usuario_email=None, usuario_id=None, rol=None, detalle=None, ip=None):
    try:
        usuario_id = int(usuario_id) if usuario_id is not None else None
    except (TypeError, ValueError):
        usuario_id = None
    evento = Auditoria(
        origen=_texto(origen, LIMITES["origen"]).upper(),
        accion=_texto(accion, LIMITES["accion"]).upper(),
        usuario_email=_texto(usuario_email, LIMITES["usuario_email"]),
        usuario_id=usuario_id,
        rol=_texto(rol, LIMITES["rol"]),
        detalle=_texto(detalle, LIMITES["detalle"]),
        ip=_texto(ip, LIMITES["ip"]),
    )
    db.session.add(evento)
    db.session.commit()
    return evento
