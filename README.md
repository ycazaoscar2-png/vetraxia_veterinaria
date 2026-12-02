# VETRAXIA · Sistema de citas para veterinaria

Sistema web para administrar clientes, mascotas, servicios, horarios y citas con ticket. Proyecto de titulación.

## Versión final

`vetraxia_con_auditoria/veterinaria_vetraxia/`: VETRAXIA (Node.js, Express y PostgreSQL en Neon) con la auditoría conectada. Incluye `servicio_auditoria/`, un servicio Flask + SQLAlchemy + MySQL (Práctica 7) que guarda los eventos del sistema.

## Historial de avances

| Etapa | Carpeta o archivo | Qué se hizo |
|---|---|---|
| 1 | `vetraxia_veterinaria.zip` | Primera versión del sistema |
| 2 | `veterinaria_vetraxia/` | Versión desarrollada del sistema |
| 3 | `veterinaria_vetraxia_mejorada/` | Corrección de la vulnerabilidad de `nodemailer` y protección del `.env` (commit `3d5cc00`) |
| 4 | `practica7_flask_mysql/` | Práctica 7: integración de MySQL con SQLAlchemy y Flask |
| 5 | `vetraxia_auditoria_cambios/` y `practica7_flask_mysql modificacion/` | Módulo de auditoría y su ajuste |
| 6 | `vetraxia_con_auditoria/` | Versión final: VETRAXIA y la práctica trabajando en conjunto |

Los archivos `.zip` son copias comprimidas de las carpetas de cada etapa. El orden exacto y las fechas están en el historial de commits del repositorio.

## Cómo ejecutar

Ver el `README.md` dentro de `vetraxia_con_auditoria/veterinaria_vetraxia/`.
