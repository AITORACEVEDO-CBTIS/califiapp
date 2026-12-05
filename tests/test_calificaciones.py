# test_calificaciones.py - Cada criterio de aceptación es una prueba
# Se ejecutan desde la carpeta califiapp con:
#     python -m unittest discover -s tests -v
import os
import sys
import unittest

# Permite importar src/calificaciones.py aunque las pruebas vivan en tests/
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from calificaciones import *


class HU01RegistrarAlumnos(unittest.TestCase):

    def test_registrar_alumno_valido(self):
        alumnos = []
        self.assertTrue(registrar_alumno(alumnos, "Ana López"))
        self.assertEqual(alumnos, ["Ana López"])

    def test_no_registrar_nombre_vacio(self):
        alumnos = []
        self.assertFalse(registrar_alumno(alumnos, "   "))
        self.assertEqual(len(alumnos), 0)

    def test_limite_30_alumnos(self):
        alumnos = ["Alumno"] * 30
        self.assertFalse(registrar_alumno(alumnos, "Luis"))
        self.assertEqual(len(alumnos), 30)

    def test_no_registrar_nombre_repetido(self):
        alumnos = ["Ana López"]
        self.assertFalse(registrar_alumno(alumnos, "Ana López"))
        self.assertFalse(registrar_alumno(alumnos, "ana lópez"))
        self.assertEqual(len(alumnos), 1)


class HU02CapturarCalificaciones(unittest.TestCase):

    def test_calificacion_valida(self):
        self.assertEqual(validar_calificacion("8.5"), 8.5)
        self.assertEqual(validar_calificacion("0"), 0)
        self.assertEqual(validar_calificacion("10"), 10)

    def test_calificacion_fuera_de_rango(self):
        self.assertIsNone(validar_calificacion("11"))
        self.assertIsNone(validar_calificacion("-1"))

    def test_calificacion_no_numerica(self):
        self.assertIsNone(validar_calificacion("ocho"))


class HU03PromedioYEstatus(unittest.TestCase):

    def test_promedio_un_decimal(self):
        self.assertEqual(calcular_promedio([7, 8, 8]), 7.7)

    def test_estatus_aprobado_en_6(self):
        self.assertEqual(obtener_estatus(6.0), "APROBADO")

    def test_estatus_reprobado(self):
        self.assertEqual(obtener_estatus(5.9), "REPROBADO")


class HU04ReporteDelGrupo(unittest.TestCase):

    def test_fila_reporte(self):
        self.assertEqual(fila_reporte("Ana", 8.0), "Ana | 8.0 | APROBADO")

    def test_promedio_grupal(self):
        self.assertEqual(promedio_grupal([8.0, 6.0, 7.0]), 7.0)

    def test_promedio_grupal_sin_alumnos(self):
        self.assertEqual(promedio_grupal([]), 0.0)


class HU05ListaDelGrupo(unittest.TestCase):

    def test_lista_en_orden_alfabetico(self):
        alumnos = ["Luis Pérez", "ana López", "Carla Ruiz"]
        self.assertEqual(lista_ordenada(alumnos), ["ana López", "Carla Ruiz", "Luis Pérez"])

    def test_lista_original_no_cambia(self):
        alumnos = ["Luis Pérez", "Ana López"]
        lista_ordenada(alumnos)
        self.assertEqual(alumnos, ["Luis Pérez", "Ana López"])

    def test_linea_de_la_lista(self):
        self.assertEqual(linea_lista(1, "Ana López"), "1. Ana López")


class HU06ConsultarAlumno(unittest.TestCase):

    def test_buscar_sin_importar_mayusculas(self):
        alumnos = ["Ana López", "Luis Pérez"]
        self.assertEqual(buscar_alumno(alumnos, " luis pérez "), "Luis Pérez")

    def test_buscar_alumno_que_no_existe(self):
        self.assertIsNone(buscar_alumno(["Ana López"], "Pedro"))


class HU02DefectoCapturaRepetida(unittest.TestCase):

    def test_solo_los_que_no_tienen_calificaciones(self):
        alumnos = ["Ana López", "Luis Pérez", "Carla Ruiz"]
        calificaciones = {"Ana López": [8.0, 9.0, 10.0]}
        self.assertEqual(alumnos_sin_calificar(alumnos, calificaciones),
                         ["Luis Pérez", "Carla Ruiz"])

    def test_todos_calificados_regresa_lista_vacia(self):
        alumnos = ["Ana López"]
        calificaciones = {"Ana López": [8.0, 9.0, 10.0]}
        self.assertEqual(alumnos_sin_calificar(alumnos, calificaciones), [])


class HU08AlumnosEnRiesgo(unittest.TestCase):

    def test_solo_aparecen_los_reprobados(self):
        calificaciones = {"Ana López": [8.0, 8.0, 8.0],
                          "Luis Pérez": [5.0, 5.0, 6.0]}
        self.assertEqual(alumnos_en_riesgo(calificaciones), [("Luis Pérez", 5.3)])

    def test_del_promedio_mas_bajo_al_mas_alto(self):
        calificaciones = {"Carla Ruiz": [5.0, 5.0, 5.0],
                          "Beto Díaz": [2.0, 3.0, 4.0]}
        self.assertEqual(alumnos_en_riesgo(calificaciones),
                         [("Beto Díaz", 3.0), ("Carla Ruiz", 5.0)])

    def test_nadie_en_riesgo(self):
        calificaciones = {"Ana López": [6.0, 6.0, 6.0]}
        self.assertEqual(alumnos_en_riesgo(calificaciones), [])


class HU09FilasDelReporte(unittest.TestCase):

    def test_cada_fila_tiene_seis_columnas(self):
        calificaciones = {"Ana López": [8.0, 9.0, 10.0]}
        self.assertEqual(filas_reporte(calificaciones),
                         [["Ana López", 8.0, 9.0, 10.0, 9.0, "APROBADO"]])

    def test_filas_de_menor_a_mayor_promedio(self):
        calificaciones = {"Carla Ruiz": [9.0, 10.0, 9.5],
                          "Beto Díaz": [3.0, 5.0, 4.0]}
        filas = filas_reporte(calificaciones)
        self.assertEqual(filas[0][0], "Beto Díaz")
        self.assertEqual(filas[1][0], "Carla Ruiz")

class HU10EstadisticasDelGrupo(unittest.TestCase):

    def test_porcentaje_de_aprobacion(self):
        self.assertEqual(porcentaje_aprobacion(3, 4), 75.0)
        self.assertEqual(porcentaje_aprobacion(1, 3), 33.3)

    def test_porcentaje_sin_alumnos(self):
        self.assertEqual(porcentaje_aprobacion(0, 0), 0.0)

    def test_estadisticas_del_grupo(self):
        calificaciones = {"Ana López": [8.0, 8.0, 8.0],
                          "Beto Díaz": [3.0, 5.0, 4.0],
                          "Carla Ruiz": [9.0, 10.0, 9.5],
                          "Luis Pérez": [5.0, 5.0, 6.0]}
        datos = estadisticas(calificaciones)
        self.assertEqual(datos["total"], 4)
        self.assertEqual(datos["aprobados"], 2)
        self.assertEqual(datos["reprobados"], 2)
        self.assertEqual(datos["porcentaje"], 50.0)
        self.assertEqual(datos["mas_bajo"], ["Beto Díaz", 4.0])
        self.assertEqual(datos["mas_alto"], ["Carla Ruiz", 9.5])

class HU11CorregirCalificaciones(unittest.TestCase):

    def test_corregir_calificacion_valida(self):
        calificaciones = {"Ana López": [8.0, 9.0, 7.0]}
        self.assertTrue(corregir_calificacion(calificaciones, "Ana López", 3, 10))
        self.assertEqual(calificaciones["Ana López"], [8.0, 9.0, 10.0])

    def test_calificacion_fuera_de_rango(self):
        calificaciones = {"Ana López": [8.0, 9.0, 7.0]}
        self.assertFalse(corregir_calificacion(calificaciones, "Ana López", 2, 11))

    def test_alumno_no_existe(self):
        calificaciones = {"Ana López": [8.0, 9.0, 7.0]}
        self.assertFalse(corregir_calificacion(calificaciones, "Pedro", 1, 9))

    def test_parcial_no_valido(self):
        calificaciones = {"Ana López": [8.0, 9.0, 7.0]}
        self.assertFalse(corregir_calificacion(calificaciones, "Ana López", 4, 9))

# HU-12 Registrar y buscar alumnos por matricula
class HU12Matriculas(unittest.TestCase):

    def test_registrar_matricula_valida(self):
        alumnos = ["Ana"]
        matriculas = {}
        self.assertTrue(registrar_matricula(alumnos, matriculas, "Ana", "260001"))
        self.assertEqual(matriculas, {"260001": "Ana"})

    def test_matricula_duplicada(self):
        alumnos = ["Ana", "Luis"]
        matriculas = {"260001": "Ana"}
        self.assertFalse(registrar_matricula(alumnos, matriculas, "Luis", "260001"))

    def test_matricula_vacia(self):
        alumnos = ["Ana"]
        matriculas = {}
        self.assertFalse(registrar_matricula(alumnos, matriculas, "Ana", ""))

    def test_alumno_no_registrado(self):
        alumnos = ["Ana"]
        matriculas = {}
        self.assertFalse(registrar_matricula(alumnos, matriculas, "Pedro", "260001"))

    def test_alumno_con_matricula(self):
        alumnos = ["Ana"]
        matriculas = {"260001": "Ana"}
        self.assertFalse(registrar_matricula(alumnos, matriculas, "Ana", "260002"))

    def test_buscar_matricula_existente(self):
        matriculas = {"260001": "Ana"}
        self.assertEqual(buscar_matricula(matriculas, "260001"), "Ana")

    def test_buscar_matricula_inexistente(self):
        matriculas = {"260001": "Ana"}
        self.assertIsNone(buscar_matricula(matriculas, "999999"))

# HU-13 Dar de baja alumnos
class HU13DarBajaAlumnos(unittest.TestCase):

    def test_baja_alumno_existente(self):
        alumnos = ["Ana", "Luis"]
        calificaciones = {"Ana": [8.0, 9.0, 10.0]}
        matriculas = {"260001": "Ana"}

        self.assertTrue(dar_baja_alumno(alumnos, calificaciones, matriculas, "Ana"))
        self.assertEqual(alumnos, ["Luis"])

    def test_baja_elimina_calificaciones(self):
        alumnos = ["Ana"]
        calificaciones = {"Ana": [8.0, 9.0, 10.0]}
        matriculas = {}

        dar_baja_alumno(alumnos, calificaciones, matriculas, "Ana")
        self.assertNotIn("Ana", calificaciones)

    def test_baja_elimina_matricula(self):
        alumnos = ["Ana"]
        calificaciones = {}
        matriculas = {"260001": "Ana"}

        dar_baja_alumno(alumnos, calificaciones, matriculas, "Ana")
        self.assertNotIn("260001", matriculas)

    def test_baja_alumno_inexistente(self):
        alumnos = ["Ana"]
        calificaciones = {}
        matriculas = {}

        self.assertFalse(dar_baja_alumno(alumnos, calificaciones, matriculas, "Pedro"))
        self.assertEqual(alumnos, ["Ana"])

    def test_baja_alumno_sin_calificaciones(self):
        alumnos = ["Ana"]
        calificaciones = {}
        matriculas = {}

        self.assertTrue(dar_baja_alumno(alumnos, calificaciones, matriculas, "Ana"))
        self.assertEqual(alumnos, [])

    def test_conservar_datos_otros_alumnos(self):
        alumnos = ["Ana", "Luis"]
        calificaciones = {"Ana": [8, 9, 10], "Luis": [7, 8, 9]}
        matriculas = {"260001": "Ana", "260002": "Luis"}

        dar_baja_alumno(alumnos, calificaciones, matriculas, "Ana")

        self.assertEqual(alumnos, ["Luis"])
        self.assertEqual(calificaciones, {"Luis": [7, 8, 9]})
        self.assertEqual(matriculas, {"260002": "Luis"})

# HU-14 Modificar datos personales del alumno
class HU14ModificarDatos(unittest.TestCase):

    def setUp(self):
        self.alumnos = ["Ana", "Luis"]
        self.calificaciones = {"Ana": [8, 9, 10], "Luis": [7, 8, 9]}
        self.matriculas = {"260001": "Ana", "260002": "Luis"}

    def test_modificar_nombre(self):
        self.assertTrue(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Ana López", "260001"))
        self.assertEqual(self.alumnos, ["Ana López", "Luis"])

    def test_modificar_matricula(self):
        self.assertTrue(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Ana", "260010"))
        self.assertNotIn("260001", self.matriculas)
        self.assertEqual(self.matriculas["260010"], "Ana")

    def test_nombre_vacio(self):
        self.assertFalse(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "", "260001"))

    def test_nombre_duplicado(self):
        self.assertFalse(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Luis", "260001"))

    def test_matricula_vacia(self):
        self.assertFalse(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Ana", ""))

    def test_matricula_duplicada(self):
        self.assertFalse(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Ana", "260002"))

    def test_alumno_inexistente(self):
        self.assertFalse(modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Pedro", "Pedro López", "260003"))

    def test_conservar_calificaciones(self):
        modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Ana López", "260001")
        self.assertNotIn("Ana", self.calificaciones)
        self.assertEqual(self.calificaciones["Ana López"], [8, 9, 10])
        self.assertEqual(self.matriculas["260001"], "Ana López")

    def test_conservar_datos_otros_alumnos(self):
        modificar_datos_alumno(
            self.alumnos, self.calificaciones, self.matriculas,
            "Ana", "Ana López", "260010")
        self.assertIn("Luis", self.alumnos)
        self.assertEqual(self.calificaciones["Luis"], [7, 8, 9])
        self.assertEqual(self.matriculas["260002"], "Luis")

# HU-15 Cuadro de honor
class HU15CuadroDeHonor(unittest.TestCase):

    def test_promedio_minimo(self):
        alumnos = ["Ana", "Luis"]
        calificaciones = {"Ana": [9, 9, 9], "Luis": [8, 8, 8]}
        self.assertEqual(cuadro_honor(alumnos, calificaciones),
                         [("Ana", 9.0)])

    def test_orden_descendente(self):
        alumnos = ["Ana", "Luis", "Carla"]
        calificaciones = {"Ana": [9, 9, 9],
                          "Luis": [10, 10, 10],
                          "Carla": [9, 9.5, 10]}
        self.assertEqual(cuadro_honor(alumnos, calificaciones),
                         [("Luis", 10.0), ("Carla", 9.5), ("Ana", 9.0)])

    def test_maximo_tres_alumnos(self):
        alumnos = ["Ana", "Luis", "Carla", "Pedro"]
        calificaciones = {"Ana": [9, 9, 9],
                          "Luis": [10, 10, 10],
                          "Carla": [9.5, 9.5, 9.5],
                          "Pedro": [10, 10, 10]}
        self.assertEqual(len(cuadro_honor(alumnos, calificaciones)), 3)

    def test_desempate_alfabetico(self):
        alumnos = ["Luis", "Carla", "Ana"]
        calificaciones = {"Luis": [9, 9, 9],
                          "Carla": [9, 9, 9],
                          "Ana": [9, 9, 9]}
        self.assertEqual(cuadro_honor(alumnos, calificaciones),
                         [("Ana", 9.0), ("Carla", 9.0), ("Luis", 9.0)])

    def test_alumno_sin_calificaciones(self):
        alumnos = ["Ana"]
        calificaciones = {}
        self.assertEqual(cuadro_honor(alumnos, calificaciones), [])

    def test_parciales_incompletos(self):
        alumnos = ["Ana"]
        calificaciones = {"Ana": [10, 10]}
        self.assertEqual(cuadro_honor(alumnos, calificaciones), [])

    def test_ningun_alumno_elegible(self):
        alumnos = ["Ana", "Luis"]
        calificaciones = {"Ana": [7, 8, 9], "Luis": [6, 7, 8]}
        self.assertEqual(cuadro_honor(alumnos, calificaciones), [])

    def test_conservar_datos_originales(self):
        alumnos = ["Luis", "Ana"]
        calificaciones = {"Luis": [9, 9, 9], "Ana": [10, 10, 10]}

        cuadro_honor(alumnos, calificaciones)

        self.assertEqual(alumnos, ["Luis", "Ana"])
        self.assertEqual(calificaciones,
                         {"Luis": [9, 9, 9], "Ana": [10, 10, 10]})

if __name__ == "__main__":
    unittest.main(verbosity=2)
