CREATE DATABASE IF NOT EXISTS lotes_semillas CHARACTER SET utf8mb4;
USE lotes_semillas;

CREATE TABLE IF NOT EXISTS lotes (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nombre_cultivo VARCHAR(80) NOT NULL,
    area_m2 INT NOT NULL,
    descripcion_lote VARCHAR(100) NOT NULL,
    cantidad_semillas INT UNSIGNED NOT NULL
);

CREATE USER IF NOT EXISTS 'lotes_app'@'127.0.0.1'
IDENTIFIED BY '1309';

GRANT SELECT, INSERT, DELETE
ON lotes_semillas.lotes
TO 'lotes_app'@'127.0.0.1';