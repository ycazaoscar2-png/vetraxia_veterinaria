"""PASO 3. Configuración de la conexión a la base de datos.

La cadena de conexión tiene este formato:
    mysql+pymysql://usuario:clave@servidor:puerto/base_de_datos
 - mysql    -> motor de base de datos
 - pymysql  -> librería (driver) que habla con MySQL
Los datos se leen del archivo .env para no escribir claves dentro del código.
"""
import os
from urllib.parse import quote_plus

from dotenv import load_dotenv

load_dotenv()


def construir_uri():
    # DATABASE_URI permite sobrescribir todo (útil para pruebas con otra base)
    uri = os.getenv("DATABASE_URI")
    if uri:
        return uri
    usuario = os.getenv("MYSQL_USER", "root")
    clave = quote_plus(os.getenv("MYSQL_PASSWORD", ""))  # protege caracteres como @ o /
    servidor = os.getenv("MYSQL_HOST", "localhost")
    puerto = os.getenv("MYSQL_PORT", "3306")
    base = os.getenv("MYSQL_DB", "sistema_web")
    return f"mysql+pymysql://{usuario}:{clave}@{servidor}:{puerto}/{base}?charset=utf8mb4"


class Config:
    SQLALCHEMY_DATABASE_URI = construir_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "cambia-este-texto")
