-- PASO 1. Crear la base de datos en MySQL
-- Antes de ejecutar: cambia CAMBIA_ESTA_CLAVE por la clave que pondrás en el archivo .env
CREATE DATABASE IF NOT EXISTS sistema_web CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Usuario propio para la aplicación (en Ubuntu, root entra por socket y no sirve con password)
CREATE USER IF NOT EXISTS 'practica7'@'localhost' IDENTIFIED BY 'CAMBIA_ESTA_CLAVE';
GRANT ALL PRIVILEGES ON sistema_web.* TO 'practica7'@'localhost';
FLUSH PRIVILEGES;
