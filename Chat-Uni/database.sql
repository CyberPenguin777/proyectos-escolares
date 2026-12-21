-- Crear base de datos
CREATE DATABASE unibot;
USE unibot;

-- ================================
-- TABLA DE USUARIOS
-- ================================
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    telegram_id BIGINT NOT NULL UNIQUE,
    nombres VARCHAR(150) NOT NULL,
    apellidos VARCHAR(150) NOT NULL,
    correo VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    rol ENUM('alumno','admin') DEFAULT 'alumno'
);

-- ================================
-- TABLA DE PROCESOS
-- ================================
CREATE TABLE procesos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,   -- Ej: Servicio Social, Residencia, Titulación
    descripcion TEXT
);

-- ================================
-- TABLA DE FASES DE CADA PROCESO
-- ================================
CREATE TABLE fases (
    id INT AUTO_INCREMENT PRIMARY KEY,
    proceso_id INT NOT NULL,
    orden INT NOT NULL,             -- orden secuencial del paso
    nombre VARCHAR(150) NOT NULL,   -- Ej: Buscar dependencia, Convocatoria, etc.
    descripcion TEXT,
    FOREIGN KEY (proceso_id) REFERENCES procesos(id)
);

-- ================================
-- TABLA DE AVANCE DE USUARIOS
-- ================================
CREATE TABLE avance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    proceso_id INT NOT NULL,
    fase_id INT NOT NULL,
    completado BOOLEAN DEFAULT FALSE,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (proceso_id) REFERENCES procesos(id),
    FOREIGN KEY (fase_id) REFERENCES fases(id)
);

-- ================================
-- TABLA DE DOCUMENTOS
-- ================================
CREATE TABLE documentos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    proceso_id INT NOT NULL,
    fase_id INT,
    nombre VARCHAR(150) NOT NULL,
    ruta VARCHAR(255) NOT NULL,     -- ruta o URL del archivo
    tipo ENUM('subido','descargable') DEFAULT 'subido',
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (proceso_id) REFERENCES procesos(id),
    FOREIGN KEY (fase_id) REFERENCES fases(id)
);

-- Insertar procesos
INSERT INTO procesos (nombre, descripcion) VALUES
('Servicio Social', 'Se realiza en séptimo semestre'),
('Residencia Profesional', 'Se realiza en noveno semestre'),
('Titulación', 'Opciones de titulación');

-- Insertar fases del Servicio Social
INSERT INTO fases (proceso_id, orden, nombre, descripcion) VALUES
(1, 1, 'Buscar la dependencia', ''),
(1, 2, 'Lanzar la convocatoria', ''),
(1, 3, 'Solicitar constancia de créditos y pagar en caja', ''),
(1, 4, 'Pre-registro', 'Documento'),
(1, 5, 'Llenar la solicitud del servicio social', 'Documento'),
(1, 6, 'Firmar carta compromiso', 'Documento'),
(1, 7, 'Llenado de 4 documentos', ''),
(1, 8, 'Evaluaciones bimestrales', 'Documentos'),
(1, 9, 'Entrega de calificaciones (3 documentos)', ''),
(1, 10, 'Carta de terminación y liberación', '');

-- Insertar fases de Residencia Profesional
INSERT INTO fases (proceso_id, orden, nombre, descripcion) VALUES
(2, 1, 'Elegir empresa en ITSVA', 'Octavo semestre'),
(2, 2, 'Vinculación institucional', ''),
(2, 3, 'Proponer proyecto', ''),
(2, 4, 'Informe técnico final', '');

-- Insertar fases de Titulación (solo opciones)
INSERT INTO fases (proceso_id, orden, nombre, descripcion) VALUES
(3, 1, 'Estancia', ''),
(3, 2, 'Residencia profesional', ''),
(3, 3, 'Tesis', ''),
(3, 4, 'Emprendurismo', ''),
(3, 5, 'Proyecto de investigación', ''),
(3, 6, 'Proyecto integral dual', ''),
(3, 7, 'EGEL', 'Examen general de egreso'),
(3, 8, 'Solicitud de titulación', 'Correo personal e institucional'),
(3, 9, 'Constancia de no adeudo', 'Firmas de servicios escolares');