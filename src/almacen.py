# almacen.py - Guardar y cargar los datos de CalifiApp (HU-07)
# Es el ÚNICO archivo de CalifiApp que toca el disco.
import csv
import json
import os
import shutil
import sys

# HU-23 Rutas compatibles con el ejecutable
CARPETA_SRC = os.path.dirname(os.path.abspath(__file__))

if getattr(sys, "frozen", False):
    CARPETA_BASE = os.path.dirname(sys.executable)
else:
    CARPETA_BASE = os.path.dirname(CARPETA_SRC)

CARPETA_DATOS = os.path.join(CARPETA_BASE, "data")

os.makedirs(CARPETA_DATOS, exist_ok=True)

RUTA_DATOS = os.path.join(CARPETA_DATOS, "califiapp.json")
RUTA_REPORTE = os.path.join(CARPETA_DATOS, "reporte_grupo.csv")


def datos_vacios():
    return {"alumnos": [], "calificaciones": {}, "matriculas": {}}


def guardar_datos(ruta, alumnos, calificaciones, matriculas=None):
    if matriculas is None:
        matriculas = {}

    datos = {
        "alumnos": alumnos,
        "calificaciones": calificaciones,
        "matriculas": matriculas
    }

    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=2)


def cargar_datos(ruta):
    if not os.path.exists(ruta):
        return datos_vacios()

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if "matriculas" not in datos:
            datos["matriculas"] = {}

        return datos

    except json.JSONDecodeError:
        return None

# HU-09 Exportar el reporte a CSV
def exportar_csv(ruta, encabezado, filas):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    try:
        with open(ruta, "w", encoding="utf-8-sig", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(encabezado)
            escritor.writerows(filas)
        return True
    except PermissionError:
        return False

# HU-13 Respaldo antes de dar de baja
def crear_respaldo(ruta, ruta_respaldo):
    if not os.path.exists(ruta):
        return False

    try:
        shutil.copy2(ruta, ruta_respaldo)
        return True

    except OSError:
        return False