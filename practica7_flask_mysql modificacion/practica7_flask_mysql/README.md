# Práctica 7 · Integración de MySQL con SQLAlchemy (Flask)

Mini sistema web en Python + Flask que guarda y consulta usuarios en una base de datos MySQL usando SQLAlchemy.

## Estructura

| Archivo | Para qué sirve |
|---|---|
| `sql/crear_base_datos.sql` | Paso 1: crea la base `sistema_web` y un usuario de MySQL |
| `requirements.txt` | Paso 2: librerías a instalar |
| `config.py` | Paso 3: cadena de conexión (lee el `.env`) |
| `extensions.py` | Crea el objeto `db` de SQLAlchemy |
| `models/usuario_model.py` | Paso 4: modelo `Usuario` (tabla `usuarios`) |
| `crear_bd.py` | Paso 5: crea las tablas con `db.create_all()` |
| `insertar_datos.py` | Paso 6: inserta un usuario desde Python |
| `consultar_datos.py` | Paso 7: consulta los usuarios |
| `app.py` + `templates/usuarios.html` | Aplicación web: formulario para guardar y tabla para consultar |

## Ejecutar en Ubuntu (WSL)

```bash
# 1) Instalar MySQL y Python
sudo apt update
sudo apt install -y mysql-server python3-venv python3-pip
sudo service mysql start

# 2) Crear la base de datos (antes, edita la clave en sql/crear_base_datos.sql)
sudo mysql < sql/crear_base_datos.sql

# 3) Entorno virtual y librerías
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 4) Configuración (pon la MISMA clave que usaste en el paso 2)
cp .env.example .env
nano .env

# 5) Crear tablas, insertar y consultar
python crear_bd.py
python insertar_datos.py
python consultar_datos.py

# 6) Abrir la aplicación web
flask --app app run --debug
# luego abrir http://127.0.0.1:5000
```

Ver los datos directamente en MySQL (evidencia):

```bash
sudo mysql -e "SELECT * FROM sistema_web.usuarios;"
```

## Auditoría: cómo se conecta con VETRAXIA

VETRAXIA (Node.js, puerto 3000) envía cada evento importante a esta aplicación (Flask, puerto 5000), que lo guarda en la tabla `auditoria` de MySQL con SQLAlchemy.

| Archivo | Para qué sirve |
|---|---|
| `models/auditoria_model.py` | Modelo `Auditoria` (tabla `auditoria`) |
| `auditoria.py` | Función `registrar()` que guarda un evento |
| `app.py` | `POST /api/auditoria` (recibe eventos con token) y `/auditoria` (página para verlos) |

Eventos de VETRAXIA que se registran: inicio de sesión (correcto o fallido), registro, recuperación y cambio de clave, citas (creada, reprogramada, cancelada, atendida, no asistió), cambios en mascotas, servicios y horarios, y mensajes de contacto. **Nunca se envían claves.**

Configuración (el MISMO token en los dos `.env`):

```bash
T=$(openssl rand -hex 16)
echo "AUDIT_TOKEN=$T" >> ~/practica7_flask_mysql/.env
printf 'AUDIT_URL=http://127.0.0.1:5000\nAUDIT_TOKEN=%s\n' "$T" >> ~/vetraxia_veterinaria/veterinaria_vetraxia_mejorada/veterinaria_vetraxia/.env
```

Si `AUDIT_URL` no está en el `.env` de VETRAXIA, la auditoría queda desactivada y VETRAXIA funciona igual.

## Evidencias para el documento

```bash
bash evidencias.sh
```

Ejecuta cada comando de la sección 6 del documento explicativo y se detiene después de cada uno para que tomes la captura.

## Problemas comunes

- `Access denied for user`: la clave del `.env` no coincide con la del archivo `.sql`.
- `Can't connect to MySQL server`: falta iniciar el servicio con `sudo service mysql start`.
- `No module named 'flask_sqlalchemy'`: falta activar el entorno (`source venv/bin/activate`) o instalar `requirements.txt`.
- `RuntimeError: 'cryptography' package is required`: ejecutar `pip install cryptography`.
