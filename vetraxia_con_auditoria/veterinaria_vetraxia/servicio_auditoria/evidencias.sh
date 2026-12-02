#!/usr/bin/env bash
# Ejecuta, uno por uno, los comandos de las evidencias del documento.
# Después de cada uno: toma la captura con Win + Shift + S y pulsa Enter.
cd "$(dirname "$0")" || exit 1

if [ -z "$VIRTUAL_ENV" ]; then
  # shellcheck disable=SC1091
  source venv/bin/activate 2>/dev/null || { echo "Primero crea el entorno: python3 -m venv venv"; exit 1; }
fi

titulo() { echo "=== EVIDENCIA $1: $2 ==="; echo; }
pausa()  { echo; read -r -p ">>> Toma la captura ahora y pulsa Enter para continuar... " _; clear; }

titulo 1 "Base de datos creada"
sudo mysql -e "SHOW DATABASES;"
pausa

titulo 2 "Librerías instaladas"
pip list | grep -i -E "flask|sqlalchemy|pymysql"
pausa

titulo 3 "Tabla creada desde el modelo"
python crear_bd.py
sudo mysql -e "DESCRIBE sistema_web.usuarios;"
pausa

titulo 4 "Inserción de datos"
python insertar_datos.py
pausa

titulo 5 "Consulta de datos"
python consultar_datos.py
sudo mysql -e "SELECT * FROM sistema_web.usuarios;"
pausa

echo "EVIDENCIA 6 (aplicación web):"
echo "  1) Ejecuta:  flask --app app run --debug"
echo "  2) Abre http://127.0.0.1:5000/usuarios y guarda al menos un usuario más con el formulario."
echo "  3) Toma la captura de la página con la tabla de usuarios."

echo
echo "EVIDENCIA 7 (auditoría de VETRAXIA en MySQL):"
echo "  1) Con VETRAXIA (npm start) y esta aplicación (flask) encendidas, inicia sesión en http://localhost:3000"
echo "  2) Ejecuta:"
echo "     sudo mysql -e \"SELECT id,fecha,origen,accion,usuario_email,rol FROM sistema_web.auditoria ORDER BY id DESC LIMIT 10;\""
echo "EVIDENCIA 8: abre http://127.0.0.1:5000/auditoria y toma la captura de la tabla."
