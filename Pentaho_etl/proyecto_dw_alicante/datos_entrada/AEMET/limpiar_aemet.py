import csv
import glob
import json
import os

archivos = sorted(glob.glob("aemet_*.txt"))

if not archivos:
    print("No se encontraron archivos 'aemet_*.txt' en el directorio actual.")
    exit(1)

meses_info = {
    1: ("Enero", "Invierno"),
    2: ("Febrero", "Invierno"),
    3: ("Marzo", "Primavera"),
    4: ("Abril", "Primavera"),
    5: ("Mayo", "Primavera"),
    6: ("Junio", "Verano"),
    7: ("Julio", "Verano"),
    8: ("Agosto", "Verano"),
    9: ("Septiembre", "Otoño"),
    10: ("Octubre", "Otoño"),
    11: ("Noviembre", "Otoño"),
    12: ("Diciembre", "Invierno"),
}

registros_limpios = []
vistos = set()

for ruta in archivos:
    with open(ruta, "r", encoding="utf-8", errors="replace") as f:
        contenido = f.read().strip()

    try:
        datos = json.loads(contenido)
    except json.JSONDecodeError:
        ultimo_cierre = contenido.rfind("},")
        if ultimo_cierre != -1:
            datos = json.loads(contenido[: ultimo_cierre + 1] + "]")
            print(f"[AVISO] El archivo '{os.path.basename(ruta)}' estaba incompleto; se rescataron los registros válidos.")
        else:
            print(f"[ERROR] No se pudo leer '{os.path.basename(ruta)}'.")
            continue

    for fila in datos:
        fecha = str(fila.get("fecha", "")).strip()
        if "-" not in fecha:
            continue

        partes = fecha.split("-")
        try:
            anio = int(partes[0])
            mes = int(partes[1])
        except ValueError:
            continue

        if mes == 13 or mes not in meses_info:
            continue

        indicativo = str(fila.get("indicativo", "")).strip()
        clave = (indicativo, anio, mes)
        if clave in vistos:
            continue
        vistos.add(clave)

        nombre_mes, temporada = meses_info[mes]

        tm_raw = fila.get("tm_mes")
        p_raw = fila.get("p_mes")

        try:
            temp_media = round(float(tm_raw), 2) if tm_raw not in (None, "") else None
        except ValueError:
            temp_media = None

        try:
            precip_total = round(float(p_raw), 2) if p_raw not in (None, "") else None
        except ValueError:
            precip_total = None

        registros_limpios.append({
            "indicativo": indicativo,
            "anio": anio,
            "mes": mes,
            "nombre_mes": nombre_mes,
            "temporada": temporada,
            "temperatura_media": temp_media,
            "precipitacion_total": precip_total,
        })

registros_limpios.sort(key=lambda r: (r["anio"], r["mes"]))

archivo_csv = "aemet_limpio.csv"
columnas = [
    "indicativo",
    "anio",
    "mes",
    "nombre_mes",
    "temporada",
    "temperatura_media",
    "precipitacion_total",
]

with open(archivo_csv, "w", newline="", encoding="utf-8") as f_csv:
    writer = csv.DictWriter(f_csv, fieldnames=columnas)
    writer.writeheader()
    writer.writerows(registros_limpios)

archivo_json = "aemet_limpio.json"
with open(archivo_json, "w", encoding="utf-8") as f_json:
    json.dump(registros_limpios, f_json, ensure_ascii=False, indent=2)

print(f"Archivos procesados: {len(archivos)}")
print(f"Total de registros mensuales limpios (sin mes 13): {len(registros_limpios)}")
print(f"Generados: '{archivo_csv}' y '{archivo_json}'")
