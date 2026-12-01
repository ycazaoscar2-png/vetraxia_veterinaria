"""PASO 7. Consultar los datos guardados.

Ejecutar:  python consultar_datos.py
"""
from app import app
from models.usuario_model import Usuario

with app.app_context():
    usuarios = Usuario.query.all()      # SELECT * FROM usuarios
    print(f"Hay {len(usuarios)} usuario(s):")
    for u in usuarios:
        print(f"  {u.id} | {u.nombre} | {u.email}")
