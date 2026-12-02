# Quedamos

Sistema web de reserva de citas. Node.js + Express + PostgreSQL. Roles: administrador y cliente.

## Ejecutar en tu computadora
1. Instala Node.js 18+ y PostgreSQL. Crea una base de datos llamada `quedamos`.
2. Copia `.env.example` como `.env` y ajusta `DATABASE_URL`, `JWT_SECRET`, `ADMIN_EMAIL` y `ADMIN_PASSWORD`.
3. `npm install`
4. `npm start`
5. Abre http://localhost:3000 (las tablas y el administrador se crean solos).

## Subir a la nube (Render + base de datos gratuita en Neon o Supabase)
1. Sube el proyecto a GitHub (sin `.env`).
2. Crea la base PostgreSQL en la nube y copia su URL de conexión.
3. En Render crea un Web Service desde tu repositorio:
   - Build Command: `npm install`
   - Start Command: `npm start`
4. En Environment agrega: `DATABASE_URL`, `DB_SSL=true`, `JWT_SECRET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`.
5. Verifica `https://tu-app.onrender.com/salud`.

## Auditoría (Flask + SQLAlchemy + MySQL)

La carpeta `servicio_auditoria/` es una aplicación Flask (puerto 5000) que guarda en MySQL, con SQLAlchemy, los eventos que envía VETRAXIA: inicios de sesión, registros, cambios de clave, citas, cambios de mascotas, servicios y horarios, y mensajes de contacto. Nunca se envían claves. Corresponde a la práctica 7 (integración de MySQL con SQLAlchemy).

1. Preparar y arrancar `servicio_auditoria` (ver su `README.md`).
2. Agregar en el `.env` de VETRAXIA: `AUDIT_URL=http://127.0.0.1:5000` y `AUDIT_TOKEN` (el mismo valor que en `servicio_auditoria/.env`).
3. Arrancar VETRAXIA con `npm start` y abrir `http://127.0.0.1:5000/auditoria` para ver los eventos.

Si `AUDIT_URL` no está en el `.env`, la auditoría queda desactivada y VETRAXIA funciona igual (por ejemplo, al publicarlo en Render).

