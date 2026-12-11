CREATE DATABASE IF NOT EXISTS turismo_clima_alicante;
USE turismo_clima_alicante;

CREATE TABLE IF NOT EXISTS Dim_Tiempo (
  id_tiempo INT AUTO_INCREMENT PRIMARY KEY,
  ano INT NOT NULL,
  mes INT NOT NULL,
  nombre_mes VARCHAR(20),
  temporada VARCHAR(20),
  UNIQUE KEY uq_anio_mes (ano, mes)
);

CREATE TABLE IF NOT EXISTS Dim_Ubicacion (
  id_ubicacion INT AUTO_INCREMENT PRIMARY KEY,
  municipio VARCHAR(100),
  provincia VARCHAR(100),
  comunidad_autonoma VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS Hecho_Turismo_Clima (
  id_tiempo INT NOT NULL,
  id_ubicacion INT NOT NULL,
  viajeros_nacionales INT,
  viajeros_extranjeros INT,
  pernoctaciones_nacionales INT,
  pernoctaciones_extranjeros INT,
  estancia_media DECIMAL(10,2),
  grado_ocupacion_plazas DECIMAL(10,2),
  grado_ocupacion_habitaciones DECIMAL(10,2),
  grado_ocupacion_fin_semana DECIMAL(10,2),
  temperatura_media DECIMAL(10,2),
  precipitacion_total DECIMAL(10,2),
  PRIMARY KEY (id_tiempo, id_ubicacion),
  FOREIGN KEY (id_tiempo) REFERENCES Dim_Tiempo(id_tiempo),
  FOREIGN KEY (id_ubicacion) REFERENCES Dim_Ubicacion(id_ubicacion)
);