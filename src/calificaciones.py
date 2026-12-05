LIMITE_ALUMNOS = 30
MINIMA_APROBATORIA = 6

# calificaciones.py - Lógica de CalifiApp (una función por criterio)
# Cada función responde a un criterio de aceptación de las HU-01 a HU-04.


# HU-01 Registrar alumnos
def nombre_repetido(alumnos, nombre):
    return buscar_alumno(alumnos, nombre) is not None


def registrar_alumno(alumnos, nombre):
    nombre = nombre.strip()
    if nombre == "" or len(alumnos) >= LIMITE_ALUMNOS:
        return False
    if nombre_repetido(alumnos, nombre):
        return False
    alumnos.append(nombre)
    return True


# HU-02 Capturar calificaciones
def validar_calificacion(texto):
    try:
        calificacion = float(texto)
    except ValueError:
        return None
    if calificacion < 0 or calificacion > 10:
        return None
    return calificacion


# HU-03 Calcular promedio y estatus
def calcular_promedio(calificaciones):
    return round(sum(calificaciones) / len(calificaciones), 1)


def obtener_estatus(promedio):
    if promedio >= MINIMA_APROBATORIA:
        return "APROBADO"
    return "REPROBADO"


# HU-04 Mostrar reporte del grupo
def fila_reporte(nombre, promedio):
    return nombre + " | " + str(promedio) + " | " + obtener_estatus(promedio)


def promedio_grupal(promedios):
    if len(promedios) == 0:
        return 0.0
    return round(sum(promedios) / len(promedios), 1)


# HU-05 Ver la lista del grupo
def lista_ordenada(alumnos):
    return sorted(alumnos, key=str.lower)


def linea_lista(numero, nombre):
    return str(numero) + ". " + nombre


# HU-06 Consultar a un alumno
def buscar_alumno(alumnos, nombre):
    nombre = nombre.strip().lower()
    for registrado in alumnos:
        if registrado.lower() == nombre:
            return registrado
    return None


# HU-02 (defecto del Sprint 2): capturar solo a los que faltan
def alumnos_sin_calificar(alumnos, calificaciones):
    pendientes = []
    for nombre in alumnos:
        if nombre not in calificaciones:
            pendientes.append(nombre)
    return pendientes


# HU-08 Ver alumnos en riesgo
def promedio_de(pareja):
    return pareja[1]


def alumnos_en_riesgo(calificaciones):
    en_riesgo = []
    for nombre in calificaciones:
        promedio = calcular_promedio(calificaciones[nombre])
        if promedio < MINIMA_APROBATORIA:
            en_riesgo.append((nombre, promedio))
    return sorted(en_riesgo, key=promedio_de)



# HU-09 Exportar el reporte a CSV
ENCABEZADO_REPORTE = ["Alumno", "Parcial 1", "Parcial 2", "Parcial 3", "Promedio", "Estatus"]


def promedio_de_fila(fila):
    return fila[4]


def filas_reporte(calificaciones):
    filas = []
    for nombre in calificaciones:
        parciales = calificaciones[nombre]
        promedio = calcular_promedio(parciales)
        fila = [nombre] + parciales + [promedio, obtener_estatus(promedio)]
        filas.append(fila)
    return sorted(filas, key=promedio_de_fila)

# HU-10 Estadísticas del grupo
def porcentaje_aprobacion(aprobados, total):
    if total == 0:
        return 0.0
    return round(aprobados * 100 / total, 1)


def estadisticas(calificaciones):
    filas = filas_reporte(calificaciones)
    promedios = []
    aprobados = 0
    for fila in filas:
        promedios.append(fila[4])
        if fila[5] == "APROBADO":
            aprobados = aprobados + 1
    return {
        "total": len(filas),
        "aprobados": aprobados,
        "reprobados": len(filas) - aprobados,
        "porcentaje": porcentaje_aprobacion(aprobados, len(filas)),
        "promedio_grupal": promedio_grupal(promedios),
        "mas_bajo": [filas[0][0], filas[0][4]],
        "mas_alto": [filas[-1][0], filas[-1][4]],
    }
# HU-11 Corregir calificaciones
def corregir_calificacion(calificaciones, nombre, parcial, nueva_calificacion):
    if nombre not in calificaciones:
        return False

    if parcial not in [1, 2, 3]:
        return False

    calificacion = validar_calificacion(str(nueva_calificacion))

    if calificacion is None:
        return False

    calificaciones[nombre][parcial - 1] = calificacion
    return True

# HU-12 Registrar y buscar alumnos por matricula
def registrar_matricula(alumnos, matriculas, nombre, matricula):
    nombre = buscar_alumno(alumnos, nombre)
    matricula = matricula.strip()

    if nombre is None:
        return False

    if matricula == "":
        return False

    if matricula in matriculas:
        return False

    if nombre in matriculas.values():
        return False

    matriculas[matricula] = nombre
    return True


def buscar_matricula(matriculas, matricula):
    matricula = matricula.strip()
    return matriculas.get(matricula)

# HU-13 Dar de baja alumnos
def dar_baja_alumno(alumnos, calificaciones, matriculas, nombre):
    nombre = buscar_alumno(alumnos, nombre)

    if nombre is None:
        return False

    alumnos.remove(nombre)

    if nombre in calificaciones:
        del calificaciones[nombre]

    for matricula in list(matriculas):
        if matriculas[matricula] == nombre:
            del matriculas[matricula]

    return True

# HU-14 Modificar datos personales del alumno
def modificar_datos_alumno(alumnos, calificaciones, matriculas,
                           nombre, nuevo_nombre, nueva_matricula):

    nombre = buscar_alumno(alumnos, nombre)
    nuevo_nombre = nuevo_nombre.strip()
    nueva_matricula = nueva_matricula.strip()

    if nombre is None:
        return False

    if nuevo_nombre == "" or nueva_matricula == "":
        return False

    for alumno in alumnos:
        if alumno != nombre:
            if alumno.lower() == nuevo_nombre.lower():
                return False

    if nueva_matricula in matriculas:
        if matriculas[nueva_matricula] != nombre:
            return False

    posicion = alumnos.index(nombre)
    alumnos[posicion] = nuevo_nombre

    if nombre in calificaciones:
        notas = calificaciones.pop(nombre)
        calificaciones[nuevo_nombre] = notas

    for matricula in list(matriculas):
        if matriculas[matricula] == nombre:
            del matriculas[matricula]

    matriculas[nueva_matricula] = nuevo_nombre

    return True

# HU-15 Cuadro de honor
def cuadro_honor(alumnos, calificaciones):
    honor = []

    for alumno in alumnos:
        if alumno in calificaciones:
            notas = calificaciones[alumno]

            if len(notas) == 3:
                promedio = calcular_promedio(notas)

                if promedio >= 9:
                    honor.append((alumno, promedio))

    honor.sort(key=lambda alumno: (-alumno[1], alumno[0].lower()))

    return honor[:3]