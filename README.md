## 1. Descripción del proyecto

Proyecto desarrollado para la asignatura de Adquisición y Preparación de Datos de la Universidad de Alicante.

El objetivo del proyecto es analizar la actividad turística hotelera en Alicante, su estacionalidad y su relación con las condiciones meteorológicas. Todo esto, usando datos procedentes del Instituto Nacional de Estadística (INE) y de la Agencia Estatal de Meteorología (AEMET).

## 2. Autores

- Carlos Batllés Ortuño.
- David Díez Pérez.
- David González Fernández.
- Mario Melero Morant.

## 3. Objetivos

- Analizar la evolución de la actividad turística hotelera en Alicante.
- Identificar y adquirir datos de fuentes abiertas y fiables.
- Evaluar la calidad, limpiar e integrar los conjuntos de datos.
- Analizar la evolución turística, la estacionalidad y su relación con la meteorología.
- Representar los resultados mediante visualizaciones que faciliten su interpretación.

## 4. Fuentes de datos

### Instituto Nacional de Estadística (INE)

Datos de la Encuesta de Ocupación Hotelera correspondientes al punto turístico de Alacant/Alicante.

- [Viajeros y pernoctaciones por puntos turísticos](https://www.ine.es/jaxiT3/Tabla.htm?t=2078&L=0).
- [Indicadores de ocupación hotelera por puntos turísticos](https://www.ine.es/jaxiT3/Tabla.htm?t=2076&L=0).
- [Estancia media por puntos turísticos](https://www.ine.es/jaxiT3/Tabla.htm?t=2077&L=0).

### Agencia Estatal de Meteorología (AEMET)

Datos climatológicos históricos utilizados para obtener la temperatura media y la precipitación acumulada mensual.

- [AEMET OpenData](https://opendata.aemet.es/).

## 5. Estructura del repositorio

El repositorio está dividido en 3 directorios principales:
diseño_datos: contiene los 3 modelos pedidos por el enunciado de la práctica, el conceptual, el físco y el lógico. Tanto imágenes como el código sql

Pentaho_etl contiene todos los archivos relacionados con la limpieza mediante Pentaho Data Integration todos los jobs etl junto los datos de entrada el código .sql para generar las tablas y el Docker.txt con las instrucciones para levantar Docker

transformacion contiene tanto el notebook encargado de la transformación y reutilización de datos como sus salidas .rdf y .ttl 

La carpeta visualizaciones contiene las visualizaciones pedidas por el enunciado de la práctica que nos permiten resolver nuestras preguntas propuestas.

## 6. Instrucciones de ejecución
  - Driver MySQL en Pentaho: Meter el archivo "mysql-connector-java-8.0.17.jar" dentro de la carpeta lib/ de tu Pentaho (pdi-ce-10.2.0.0-222) antes de abrir Spoon.

  - Levantar MySQL con Docker: Lanzar los comandos de "docker.txt" en la terminal para arrancar el contenedor y crear las tablas, se usa el puerto 3306, tenerlo libre

  - Ejecutar el Job: Abrir Spoon, cargar "00_ejecutar_ETL.kjb", sin mover los archivos de sus carpetas para no romper las rutas relativas, y dale al Run.

  - Comprobar y listo: Verificar que todos los pasos salgan en verde sin errores en el log inferior y ya estará la base de datos terminada.

## 7. Resultados

A partir de las visualizaciones generadas sobre el conjunto de datos integrado (2005–2026), se extraen las siguientes conclusiones principales:

- **Crecimiento histórico y shocks externos:** Las pernoctaciones hoteleras en Alicante presentan una tendencia estructural al alza durante todo el periodo (pasando de ~115.000 mensuales en 2005–2007 a superar las 200.000 en 2025–2026), interrumpida únicamente por el estancamiento de la crisis de 2008–2012 y el desplome puntual por el cierre sanitario de primavera de 2020.
- **Patrón estacional y procedencia:** La mayor afluencia se concentra en verano (pico en agosto con 78,2 mil viajeros de media) y la menor en invierno (mínimo en enero con 41,3 mil). El turismo nacional presenta una fuerte estacionalidad estival, mientras que el turismo extranjero mantiene un flujo más estable a lo largo del año.
- **Reducción progresiva de la estacionalidad:** El coeficiente de variación anual de las pernoctaciones ha descendido del ~40 % en 2009–2013 al 21,8 %–23 % en 2024–2025, reflejando una desestacionalización impulsada por la demanda internacional fuera de verano.
- **Impacto de las condiciones meteorológicas:** La temperatura media mensual muestra una correlación lineal positiva fuerte con el grado de ocupación hotelera ($r = 0{,}80$), actuando como principal motor del ciclo estacional. Por el contrario, las precipitaciones apenas influyen en la ocupación mensual ($r = -0{,}10$).

## 8. Referencias

- [Instituto Nacional de Estadística](https://www.ine.es/).
- [Agencia Estatal de Meteorología](https://www.aemet.es/).
- [Schema.org](https://schema.org/).
- [RDFLib](https://rdflib.readthedocs.io/).
- [Wikidata](https://www.wikidata.org/).
- [GeoNames](https://www.geonames.org/).
- [MySQL](https://dev.mysql.com/doc/).

## Licencia

El código propio desarrollado en este proyecto se distribuye bajo la licencia MIT.

Los datos procedentes del INE y AEMET están sujetos a las condiciones de uso y reutilización establecidas por sus respectivos organismos.

Proyecto desarrollado con fines académicos durante el curso 2026-2027.
