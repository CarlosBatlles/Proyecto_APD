
-- Creación del almacén de datos
CREATE SCHEMA IF NOT EXISTS turismo_clima_alicante
    DEFAULT CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE turismo_clima_alicante;

-- 1. Dimensión Tiempo
CREATE TABLE IF NOT EXISTS Dim_Tiempo (
    id_tiempo INT NOT NULL AUTO_INCREMENT,
    mes TINYINT UNSIGNED NOT NULL,
    nombre_mes VARCHAR(20) NOT NULL,
    temporada VARCHAR(20) NOT NULL,
    ano SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (id_tiempo),
    UNIQUE KEY uq_anio_mes (ano, mes)
) ENGINE = InnoDB;

-- 2. Dimensión Ubicación
CREATE TABLE IF NOT EXISTS Dim_Ubicacion (
    id_ubicacion INT NOT NULL AUTO_INCREMENT,
    municipio VARCHAR(100) NOT NULL,
    provincia VARCHAR(100) NOT NULL,
    comunidad_autonoma VARCHAR(100) NOT NULL,
    PRIMARY KEY (id_ubicacion),
    UNIQUE KEY uq_ubicacion (
        municipio, provincia, comunidad_autonoma
    )
) ENGINE = InnoDB;

-- 3. Tabla de hechos
CREATE TABLE IF NOT EXISTS Hecho_Turismo_Clima (
    id_tiempo INT NOT NULL,
    id_ubicacion INT NOT NULL,

    -- Medidas aditivas
    viajeros_nacionales INT DEFAULT NULL,
    viajeros_extranjeros INT DEFAULT NULL,
    pernoctaciones_nacionales INT DEFAULT NULL,
    pernoctaciones_extranjeros INT DEFAULT NULL,
    precipitacion_total DECIMAL(8,2) DEFAULT NULL,

    -- Medidas semiaditivas
    establecimientos_abiertos INT DEFAULT NULL,
    plazas_estimadas INT DEFAULT NULL,
    habitaciones_estimadas INT DEFAULT NULL,
    personal_empleado INT DEFAULT NULL,

    -- Medidas no aditivas
    estancia_media DECIMAL(5,2) DEFAULT NULL,
    grado_ocupacion_plazas DECIMAL(5,2) DEFAULT NULL,
    grado_ocupacion_habitaciones DECIMAL(5,2) DEFAULT NULL,
    grado_ocupacion_fin_semana DECIMAL(5,2) DEFAULT NULL,
    temperatura_media DECIMAL(5,2) DEFAULT NULL,

    -- Claves e índices
    PRIMARY KEY (id_tiempo, id_ubicacion),
    INDEX idx_hecho_ubicacion (id_ubicacion),

    CONSTRAINT fk_hecho_tiempo
        FOREIGN KEY (id_tiempo)
        REFERENCES Dim_Tiempo(id_tiempo)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT fk_hecho_ubicacion
        FOREIGN KEY (id_ubicacion)
        REFERENCES Dim_Ubicacion(id_ubicacion)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE = InnoDB;
