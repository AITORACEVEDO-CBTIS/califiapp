# CalifiApp

Registrar y consultar las calificaciones de un grupo desde la consola.

Proyecto Scrum del **Submódulo 2: Aplica metodologías ágiles para el desarrollo de software**
CBTIS No. 200 · Programación · 3AM PGR · Docente: Mtro. Omar Torres Sánchez

## Equipo Scrum

| Rol | Integrante |
|---|---|
| Product Owner | Gerson Narvaez Liahut |
| Scrum Master | Aitor Ricardo Acevedo Avila |
| Equipo de desarrollo | Aitor y Gerson |

## Historias de usuario terminadas

| HU | Historia | Estado |
|----|----------|--------|
| HU-01 | Registrar alumnos (máximo 30, sin nombres repetidos) | Terminada |
| HU-02 | Capturar calificaciones de 0 a 10 | Terminada (Sprint 2: solo pide a los que faltan) |
| HU-03 | Calcular promedio y estatus (aprueba con 6) | Terminada |
| HU-04 | Mostrar reporte del grupo | Terminada |
| HU-05 | Ver la lista del grupo en orden alfabético con su total | Terminada (Sprint 1) |
| HU-06 | Consultar a un alumno: sus parciales y su promedio | Terminada (Sprint 1) |
| HU-07 | Guardar el grupo en data/califiapp.json y cargarlo al abrir | Terminada (Sprint 2) |
| HU-08 | Ver alumnos en riesgo (promedio menor a 6), del más bajo al más alto | Terminada (Sprint 2) |
| HU-09 | Exportar reporte a Excel mediante archivo CSV | Terminada (Sprint 3) |
| HU-10 | Mostrar estadísticas del grupo, aprobados, reprobados y promedios | Terminada (Sprint 3) |
| HU-11 | Corregir calificaciones de un alumno | Terminada (Sprint 4) |
| HU-12 | Registrar y buscar alumnos por matrícula | Terminada (Sprint 4) |
| HU-13 | Dar de baja alumnos por nombre o matrícula con respaldo automático | Terminada (Sprint 4) |
| HU-14 | Modificar el nombre y matrícula del alumno sin perder sus calificaciones | Terminada (Sprint 4) |
| HU-15 | Mostrar el cuadro de honor con los tres mejores promedios del grupo | Terminada (Sprint 4) |
| HU-23 | Convertir CalifiApp en una aplicación ejecutable para Windows con icono personalizado | Terminada (Sprint 4) |

## Sprint 1 (9 y 10 de noviembre de 2026)

**Objetivo del Sprint:** que el docente pueda consultar a su grupo sin salir de la aplicación.
Incremento: opciones 5 (HU-05) y 6 (HU-06), 18 pruebas. Velocidad: 6 puntos.

## Sprint 2 (17 y 20 de noviembre de 2026)

**Objetivo del Sprint:** que CalifiApp recuerde al grupo al cerrarla y le avise al docente qué alumnos van reprobando.

Incremento: módulo `almacen.py` (HU-07), opción 7 (HU-08) y corrección del defecto de captura. 26 pruebas. Velocidad: 7 puntos.

Lo que aprendimos en el Sprint 2: al guardar los datos apareció un defecto que antes no se notaba (la opción 2 volvía a pedir las calificaciones de todos y las sobrescribía). Lo corregimos dentro del sprint porque ponía en riesgo el objetivo.

## Sprint 3 - CalifiApp

**Objetivo del Sprint:** mejorar CalifiApp agregando nuevas funciones para exportar las calificaciones a Excel y consultar las estadísticas del grupo.

Durante este sprint, Gerson y yo trabajamos en las historias HU-09 y HU-10. Agregamos la opción 8 para exportar los reportes a un archivo CSV que se puede abrir en Excel y la opción 9 para consultar las estadísticas de los alumnos.

También mejoramos el código para evitar repetir instrucciones y agregamos un modo de ejemplo para probar el programa sin modificar los datos originales.

Al finalizar realizamos 33 pruebas que salieron correctamente. También utilizamos un entorno virtual de Python para comprobar que CalifiApp funcionara desde una copia limpia.

La HU-11 quedó como historia de reserva durante el Sprint 3 y fue implementada durante el Sprint 4.

## Sprint 4 - CalifiApp 2.0

**Modalidad de trabajo:** Individual

**Objetivo del Sprint:** mejorar la gestión de los alumnos y sus calificaciones mediante nuevas funcionalidades

### HU-11 Corregir calificaciones

En esta primera modificación agregué una opción que permite corregir las calificaciones de un alumno sin tener que volver a registrarlo

Primero realicé cuatro pruebas que me permitieron comprobar los posibles errores y posteriormente desarrollé la función para corregir las calificaciones

También comprobé que los cambios se guardaran correctamente incluso después de cerrar y volver a abrir la aplicación

**Resultados:**
- 37 pruebas automatizadas exitosas
- Nueva opción 10 en el menú principal
- Actualización automática del promedio y estatus
- Persistencia de datos comprobada
- Recuperación de los datos originales mediante un respaldo

### HU-12 Registrar y buscar alumnos por matrícula

En esta segunda modificación agregué una función que permite registrar y buscar alumnos mediante una matrícula única ya que anteriormente solamente se podían consultar por su nombre

Primero realicé las pruebas automatizadas y posteriormente desarrollé las funciones necesarias para evitar matrículas vacías o duplicadas

También modifiqué el almacenamiento JSON para guardar las matrículas sin perder los alumnos y las calificaciones que ya estaban registrados

Al finalizar comprobé que las matrículas se conservaran después de cerrar y volver a abrir CalifiApp y también recuperé los datos originales mediante una copia de seguridad

**Resultados:**
- 47 pruebas automatizadas exitosas
- 10 comprobaciones manuales exitosas
- Registro de alumnos con matrícula única
- Opción 11 para asignar matrículas
- Opción 12 para buscar alumnos por matrícula
- Validación de matrículas vacías y duplicadas
- Compatibilidad con archivos JSON anteriores
- Persistencia de datos comprobada

### HU-13 Dar de baja alumnos

En esta tercera modificación agregué una función que permite dar de baja alumnos mediante su nombre o matrícula para mantener actualizada la lista del grupo

Primero realicé las pruebas automatizadas en rojo y posteriormente desarrollé la lógica necesaria para retirar al alumno junto con sus calificaciones y matrícula

También agregué una confirmación antes de realizar la baja y un respaldo automático para evitar la pérdida accidental de información

Al finalizar realicé diferentes pruebas en modo ejemplo y en modo normal para comprobar que los cambios se guardaran correctamente sin afectar los datos de los demás alumnos

**Resultados:**
- 56 pruebas automatizadas exitosas
- 9 nuevas pruebas automatizadas
- 9 comprobaciones manuales exitosas
- Opción 13 para dar de baja alumnos
- Búsqueda por nombre o matrícula
- Confirmación y cancelación de bajas
- Creación automática de respaldos
- Almacenamiento permanente comprobado
- Conservación de los datos originales

### HU-14 Modificar datos personales del alumno

En esta cuarta modificación agregué una función que permite modificar el nombre y la matrícula de un alumno sin perder sus calificaciones

Primero realicé las pruebas automatizadas en rojo y después desarrollé las funciones necesarias para evitar nombres y matrículas vacías o duplicadas

También reutilicé la función de respaldo automático de la modificación anterior y agregué una confirmación antes de guardar los cambios

Al finalizar realicé diferentes pruebas en modo ejemplo y en modo normal para comprobar que los datos modificados se conservaran después de cerrar y volver a abrir CalifiApp

**Resultados:**
- 65 pruebas automatizadas exitosas
- 9 nuevas pruebas automatizadas
- 12 comprobaciones manuales exitosas
- Opción 14 para modificar datos personales
- Búsqueda por nombre o matrícula
- Validación de datos vacíos y duplicados
- Confirmación y cancelación de modificaciones
- Conservación de las calificaciones
- Creación automática de respaldos
- Almacenamiento permanente comprobado
- Recuperación de los datos originales

### HU-15 Cuadro de honor

En esta quinta modificación agregué una función que permite mostrar a los tres alumnos con los mejores promedios del grupo siempre y cuando tengan un promedio mínimo de 9 y sus tres parciales registrados

Primero realicé las pruebas automatizadas en rojo y después desarrollé la lógica necesaria para ordenar los promedios del más alto al más bajo y ordenar alfabéticamente a los alumnos cuando tienen el mismo promedio

También agregué la opción 15 al menú principal para que el docente pueda consultar el cuadro de honor desde la terminal

Al finalizar realicé diferentes pruebas en modo ejemplo y en modo normal para comprobar su funcionamiento y verificar que no se modificaran los datos originales

**Resultados:**
- 73 pruebas automatizadas exitosas
- 8 nuevas pruebas automatizadas
- 7 comprobaciones manuales exitosas
- Opción 15 para consultar el cuadro de honor
- Promedio mínimo de 9
- Máximo de tres alumnos
- Desempate por orden alfabético
- Exclusión de alumnos sin calificaciones
- Mensaje cuando ningún alumno cumple los requisitos
- Funcionamiento en modo ejemplo y modo normal
- Conservación de los datos originales

### HU-23 Aplicación ejecutable con icono personalizado

En esta sexta modificación Gerson y yo decidimos convertir CalifiApp en una aplicación ejecutable para que otras personas puedan utilizar nuestro programa de una manera más sencilla sin necesidad de abrir Visual Studio Code

Primero diseñamos un icono personalizado con colores azul y verde y después utilizamos Pillow para convertir nuestra imagen al formato ICO

También modificamos las rutas de almacenamiento en almacen.py para que la aplicación pudiera guardar sus propios datos sin modificar los registros originales del proyecto

Después utilizamos PyInstaller para generar el archivo CalifiApp.exe manteniendo todas las funciones dentro de la terminal sin utilizar Tkinter

Al finalizar comprobamos las 15 opciones del programa y realizamos pruebas en tres computadoras diferentes incluyendo una computadora de la escuela y otra donde los comandos de Python no estaban disponibles para comprobar que nuestra aplicación pudiera funcionar sin necesidad de instalar Python por separado

**Resultados:**

- 73 pruebas automatizadas exitosas
- 15 opciones del menú comprobadas
- Icono personalizado de CalifiApp
- Generación del archivo CalifiApp.exe
- Apertura mediante doble clic
- Funcionamiento exclusivamente en terminal
- Exportación de reportes CSV
- Almacenamiento permanente comprobado
- Creación de respaldos automáticos
- Conservación de los datos originales
- Funcionamiento comprobado en tres computadoras
- Funcionamiento sin instalar Python por separado
- 12 criterios de aceptación cumplidos
- 10 tareas de desarrollo completadas
- Integración del código mediante el Pull Request #48


## Cómo ejecutar

Abre PowerShell **dentro de la carpeta califiapp** y escribe:

```
python src/main.py
```

Si `python` no se reconoce, usa `py src/main.py`.

Los datos se guardan solos en `data/califiapp.json` cada vez que registras alumnos o capturas calificaciones.

### Modo de ejemplo

También podemos ejecutar CalifiApp con datos de ejemplo utilizando este comando:

```powershell
python src/main.py --ejemplo
```

Este modo carga tres alumnos de ejemplo: Ana Ejemplo, Beto Ejemplo y Carla Ejemplo.

Nos sirve para comprobar que el programa funciona sin modificar las calificaciones originales guardadas en califiapp.json.

## Cómo correr las pruebas

```
python -m unittest discover -s tests -v
```

Debe decir **Ran 73 tests** y **OK**.

## Estructura del proyecto

```
califiapp/
├── README.md
├── MANUAL.md
├── .gitignore
├── CalifiApp.spec
├── assets/
│   ├── califiapp.png
│   └── califiapp.ico
├── build/
├── dist/
│   ├── CalifiApp.exe
│   └── data/
├── data/
│   ├── LEEME.txt
│   ├── califiapp.json
│   └── reporte_grupo.csv
├── src/
│   ├── main.py
│   ├── calificaciones.py
│   └── almacen.py
└── tests/
    ├── test_calificaciones.py (62 pruebas)
    └── test_almacen.py         (11 pruebas)

Total: 73 pruebas
```

## Definición de Terminado (DoD)

Una tarjeta pasa a **Terminado** solo si cumple las 4:

- [ ] Cumple los criterios de aceptación de su historia.
- [ ] Las pruebas pasan: `python -m unittest discover -s tests` dice **OK**.
- [ ] Un compañero del equipo revisó el cambio en la pantalla.
- [ ] El README quedó actualizado.

## Reglas del equipo

- Antes de mover una tarjeta a Terminado corre las pruebas: deben decir **OK**.
- Primero la prueba (rojo), luego el código (verde).
- Solo `almacen.py` abre archivos; `calificaciones.py` y `main.py` no tocan el disco.
- Al final de cada clase respalda la carpeta **califiapp** completa (USB, Drive o Classroom): la PC del laboratorio se congela.
