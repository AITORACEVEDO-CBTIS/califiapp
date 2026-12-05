# Manual de usuario de CalifiApp



## 1. Abrir CalifiApp

1. Abre Visual Studio Code y entra a la carpeta `califiapp`.
2. En la parte superior selecciona **Terminal → Nueva terminal**.
3. Escribe `python src/main.py` y presiona Enter para iniciar CalifiApp

> ¿Solo quieres conocer el programa? Usa `python src/main.py --ejemplo`: carga 3 alumnos de práctica y no guarda sus datos en califiapp.json.

### Abrir CalifiApp como aplicación de Windows

También podemos utilizar CalifiApp mediante su archivo ejecutable sin necesidad de instalar Python ni abrir Visual Studio Code

1. Localiza el archivo CalifiApp.exe
2. Guarda la aplicación en una carpeta propia
3. Haz doble clic sobre el icono de CalifiApp
4. Selecciona cualquiera de las 15 opciones del menú
5. Para cerrar la aplicación selecciona la opción 0

La aplicación genera automáticamente una carpeta data donde guarda las calificaciones, matrículas, reportes y respaldos

Para compartir CalifiApp con otra persona solamente se debe compartir el archivo CalifiApp.exe sin incluir la carpeta data

La aplicación se mantiene completamente en terminal y su funcionamiento fue comprobado en tres computadoras con Windows incluyendo una donde Python no estaba disponible

También comprobamos que la aplicación puede registrar alumnos, guardar sus datos y recuperarlos después de cerrar y volver a abrir el programa sin necesidad de instalar Python por separado


## 2. Las opciones, una por una

| Opción | Qué hace | Cómo se usa |
|--------|----------|-------------|
| 1. Registrar alumnos | Permite registrar hasta 30 alumnos con una matrícula única | Escribe el nombre del alumno y después su matrícula |
| 2. Capturar calificaciones | Guarda las tres calificaciones parciales de cada alumno | Escribe las calificaciones del 0 al 10 |
| 3. Calcular promedio y estatus | Muestra el promedio y si el alumno aprobó o reprobó | Escribe 3 en el menú y presiona Enter |
| 4. Mostrar reporte del grupo | Muestra las calificaciones, el promedio y el estatus de cada alumno | Escribe 4 en el menú y presiona Enter |
| 5. Ver lista del grupo | Muestra los nombres de los alumnos en orden alfabético | Escribe 5 en el menú y presiona Enter |
| 6. Consultar a un alumno | Permite consultar las calificaciones y el promedio de un alumno | Escribe 6 y después el nombre del alumno |
| 7. Ver alumnos en riesgo | Muestra los alumnos que tienen un promedio menor a 6 | Escribe 7 en el menú y presiona Enter |
| 8. Exportar reporte a Excel | Crea un archivo CSV con las calificaciones del grupo | Escribe 8 y abre reporte_grupo.csv con Excel |
| 9. Estadísticas del grupo | Muestra aprobados, reprobados, porcentaje de aprobación y promedios | Escribe 9 en el menú y presiona Enter |
| 10. Corregir calificaciones | Permite modificar cualquiera de los tres parciales de un alumno | Escribe 10, introduce el nombre del alumno, selecciona el parcial y escribe la nueva calificación |
| 11. Asignar matrícula | Permite asignar una matrícula a un alumno registrado anteriormente | Escribe 11, introduce el nombre del alumno y su matrícula |
| 12. Buscar alumno por matrícula | Permite consultar las calificaciones, promedio y estatus mediante una matrícula | Escribe 12 e introduce la matrícula del alumno |
| 13. Dar de baja alumnos | Permite dar de baja a un alumno por su nombre o matrícula y crear un respaldo automático en modo normal | Escribe 13, introduce el nombre o matrícula del alumno y confirma con S o cancela con N |
| 14. Modificar datos personales | Permite modificar el nombre y matrícula de un alumno sin perder sus calificaciones y crear un respaldo automático en modo normal | Escribe 14, busca al alumno por nombre o matrícula, introduce los nuevos datos y confirma con S o cancela con N |
| 15. Cuadro de honor | Muestra hasta tres alumnos con los mejores promedios del grupo con un mínimo de 9 y sus tres parciales registrados | Escribe 15 en el menú y presiona Enter |
| 0. Salir | Cierra CalifiApp | Escribe 0 en el menú y presiona Enter |

## 3. ¿Dónde quedan mis datos?

- Las calificaciones y los nombres de los alumnos se guardan automáticamente en `data/califiapp.json`.
- Cuando utilizamos la opción 8, se crea el archivo `data/reporte_grupo.csv`, que podemos abrir en Excel.
- Si utilizamos el modo `--ejemplo`, los datos de práctica no se guardan en el archivo original.

## 4. Si algo sale mal

| Mensaje | Qué hacer |
|---------|-----------|
| Primero captura calificaciones (opción 2) | Regresa al menú y selecciona la opción 2 para registrar las calificaciones |
| No se pudo exportar | Cierra el archivo reporte_grupo.csv en Excel e intenta nuevamente |
| CalifiApp inicia vacía porque el archivo está dañado | Revisa el archivo califiapp.json y recupera una copia de respaldo si tienes una |
