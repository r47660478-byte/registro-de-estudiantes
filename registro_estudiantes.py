import csv
from pathlib import Path

carpeta = Path(__file__).resolve().parent
archivo_registro = carpeta / "estudiantes.csv"

# diccionario donde se guardan los estudiantes, la llave es el ID
estudiantes = {}


# Lectura y escritura del archivo CSV
def leer_datos(fila):
    return {
        "nombre": fila["nombre"],
        "asistencia": float(fila["asistencia"]),
        "horas_estudio": float(fila["horas_estudio"]),
        "entregadas": int(fila["act_entregadas"]),
        "asignadas": int(fila["act_asignadas"]),
        "horas_sueno": float(fila["horas_sueno"]),
        "promedio": float(fila["promedio"])
    }


def cargar():
    try:
        with open(archivo_registro, encoding="utf-8-sig", newline="") as archivo:
            for fila in csv.DictReader(archivo):
                clave = fila["id"].strip().upper()
                estudiantes[clave] = leer_datos(fila)
    except FileNotFoundError:
        print("Todavía no hay estudiantes registrados")


def guardar():
    with open(archivo_registro, "w", encoding="utf-8", newline="") as archivo:
        tabla = csv.writer(archivo)
        tabla.writerow(["id", "nombre", "asistencia", "horas_estudio", "act_entregadas",
                        "act_asignadas", "horas_sueno", "promedio"])
        for clave, datos in estudiantes.items():
            tabla.writerow([clave, datos["nombre"], datos["asistencia"], datos["horas_estudio"],
                            datos["entregadas"], datos["asignadas"], datos["horas_sueno"], datos["promedio"]])


def validar(datos):
    if datos["asistencia"] < 0 or datos["asistencia"] > 100:
        print("La asistencia debe estar entre 0 y 100")
        return False
    if datos["promedio"] < 0 or datos["promedio"] > 10:
        print("La calificación debe estar entre 0 y 10")
        return False
    if datos["horas_estudio"] < 0:
        print("Las horas de estudio no pueden ser negativas")
        return False
    if datos["horas_sueno"] < 0 or datos["horas_sueno"] > 24:
        print("Las horas de sueño deben estar entre 0 y 24")
        return False
    if datos["entregadas"] < 0 or datos["asignadas"] < 0:
        print("Las actividades no pueden ser negativas")
        return False
    if datos["entregadas"] > datos["asignadas"]:
        print("Las actividades entregadas no pueden superar las asignadas")
        return False
    return True


# Registro y consulta de estudiantes

def pedir_datos():
    nombre = input("Ingrese el nombre: ")
    try:
        asistencia = float(input("Ingrese la asistencia (%): "))
        horas_estudio = float(input("Ingrese las horas de estudio por semana: "))
        entregadas = int(input("Ingrese las actividades entregadas: "))
        asignadas = int(input("Ingrese las actividades asignadas: "))
        horas_sueno = float(input("Ingrese las horas de sueño por día: "))
        promedio = float(input("Ingrese el promedio final: "))
    except ValueError:
        print("Datos incorrectos, ingrese números")
        return None

    return {
        "nombre": nombre,
        "asistencia": asistencia,
        "horas_estudio": horas_estudio,
        "entregadas": entregadas,
        "asignadas": asignadas,
        "horas_sueno": horas_sueno,
        "promedio": promedio
    }


def registrar():
    clave = input("Ingrese el ID del estudiante: ").strip().upper()
    if clave in estudiantes:
        print("Ya existe un estudiante con ese ID")
        return
    datos = pedir_datos()
    if datos is not None and validar(datos):
        estudiantes[clave] = datos
        guardar()
        print("Estudiante registrado correctamente")


def mostrar(clave):
    datos = estudiantes[clave]
    print("\nID:", clave)
    print("Nombre:", datos["nombre"])
    print("Asistencia:", datos["asistencia"], "%")
    print("Horas de estudio:", datos["horas_estudio"])
    print("Actividades:", datos["entregadas"], "de", datos["asignadas"])
    print("Horas de sueño:", datos["horas_sueno"])
    print("Promedio:", datos["promedio"])


def consultar():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    print("1. Consultar un estudiante")
    print("2. Mostrar todos")
    opcion = input("Opción: ")

    if opcion == "1":
        clave = input("Ingrese el ID: ").strip().upper()
        if clave in estudiantes:
            mostrar(clave)
        else:
            print("No se encontró un estudiante con ese ID")
    elif opcion == "2":
        for clave in estudiantes:
            mostrar(clave)
        print("Total de estudiantes:", len(estudiantes))
    else:
        print("Opción inválida")


def modificar():
    clave = input("Ingrese el ID del estudiante: ").strip().upper()
    if clave not in estudiantes:
        print("No se encontró un estudiante con ese ID")
        return
    mostrar(clave)
    print("\nIngrese los nuevos datos")
    datos = pedir_datos()
    if datos is not None and validar(datos):
        estudiantes[clave] = datos
        guardar()
        print("Estudiante modificado")


def eliminar():
    clave = input("Ingrese el ID del estudiante: ").strip().upper()
    if clave in estudiantes:
        confirmar = input("¿Seguro que desea eliminarlo? (s/n): ")
        if confirmar.lower() == "s":
            del estudiantes[clave]
            guardar()
            print("Estudiante eliminado")
    else:
        print("No se encontró un estudiante con ese ID")


def importar():
    nombre_archivo = input("Ingrese el nombre del archivo CSV: ")
    agregados = 0
    rechazados = 0
    try:
        with open(carpeta / nombre_archivo, encoding="utf-8-sig", newline="") as archivo:
            for fila in csv.DictReader(archivo):
                try:
                    clave = fila["id"].strip().upper()
                    datos = leer_datos(fila)
                except (KeyError, ValueError, TypeError):
                    rechazados += 1
                    continue

                if clave in estudiantes:
                    print(clave, "rechazado: ID duplicado")
                    rechazados += 1
                elif validar(datos):
                    estudiantes[clave] = datos
                    agregados += 1
                else:
                    rechazados += 1
        guardar()
        print("Estudiantes agregados:", agregados)
        print("Estudiantes rechazados:", rechazados)
    except FileNotFoundError:
        print("No se encontró el archivo")


# Estadísticas y gráficas del grupo

def clasificar(promedio):
    if promedio >= 9:
        return "Alto"
    elif promedio >= 7:
        return "Medio"
    else:
        return "Bajo"


def estadisticas():
    if len(estudiantes) < 2:
        print("Se necesitan al menos 2 estudiantes")
        return

    promedios = []
    horas = []
    asistencias = []
    for datos in estudiantes.values():
        promedios.append(datos["promedio"])
        horas.append(datos["horas_estudio"])
        asistencias.append(datos["asistencia"])

    cantidad = len(promedios)

    # promedio general
    media = sum(promedios) / cantidad

    # mediana
    ordenados = sorted(promedios)
    if cantidad % 2 == 0:
        mediana = (ordenados[cantidad // 2 - 1] + ordenados[cantidad // 2]) / 2
    else:
        mediana = ordenados[cantidad // 2]

    # moda (la calificación que más se repite)
    conteo = {}
    for calificacion in promedios:
        if calificacion in conteo:
            conteo[calificacion] += 1
        else:
            conteo[calificacion] = 1
    mayor_repeticion = max(conteo.values())
    moda = []
    for calificacion, veces in conteo.items():
        if veces == mayor_repeticion:
            moda.append(calificacion)

    # varianza y desviación estándar (muestral)
    suma = 0
    for calificacion in promedios:
        suma += (calificacion - media) ** 2
    varianza = suma / (cantidad - 1)
    desviacion = varianza ** 0.5

    # aprobados y reprobados (se aprueba con 6 o más)
    aprobados = 0
    for calificacion in promedios:
        if calificacion >= 6:
            aprobados += 1
    porcentaje_aprobados = aprobados / cantidad * 100

    print("\n----- ESTADÍSTICA DESCRIPTIVA -----")
    print("Número de estudiantes:", cantidad)
    print("Promedio general del grupo:", round(media, 2))
    print("Calificación máxima:", max(promedios))
    print("Calificación mínima:", min(promedios))
    print("Mediana:", round(mediana, 2))
    print("Moda:", moda)
    print("Desviación estándar:", round(desviacion, 2))
    print("Varianza:", round(varianza, 2))
    print("Promedio de horas de estudio:", round(sum(horas) / cantidad, 2))
    print("Porcentaje promedio de asistencia:", round(sum(asistencias) / cantidad, 2), "%")
    print("Aprobados:", round(porcentaje_aprobados, 2), "%")
    print("Reprobados:", round(100 - porcentaje_aprobados, 2), "%")

    # clasificaciócantidad
    categorias = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for calificacion in promedios:
        categorias[clasificar(calificacion)] += 1

    print("\n----- CLASIFICACIÓN -----")
    print("Rendimiento alto (9.0 - 10):", categorias["Alto"], "estudiantes,",
          round(categorias["Alto"] / cantidad * 100, 1), "%")
    print("Rendimiento medio (desde 7 hasta menos de 9):", categorias["Medio"], "estudiantes,",
          round(categorias["Medio"] / cantidad * 100, 1), "%")
    print("Rendimiento bajo (menor a 7):", categorias["Bajo"], "estudiantes,",
          round(categorias["Bajo"] / cantidad * 100, 1), "%")

    ver = input("\n¿Desea ver las gráficas? (s/n): ")
    if ver.lower() == "s":
        graficas(categorias, promedios)


def graficas(categorias, promedios):
    import matplotlib.pyplot as plt

    plt.figure()
    plt.bar(categorias.keys(), categorias.values(), color=["green", "orange", "red"])
    plt.title("Estudiantes por categoría de rendimiento")
    plt.xlabel("Categoría")
    plt.ylabel("Número de estudiantes")
    plt.savefig("grafica_categorias.png")
    plt.show()

    plt.figure()
    plt.hist(promedios, bins=10, range=(0, 10), edgecolor="black")
    plt.title("Distribución de calificaciones")
    plt.xlabel("Promedio final (0 a 10)")
    plt.ylabel("Número de estudiantes")
    plt.savefig("grafica_calificaciones.png")
    plt.show()


# Menú principal

cargar()

while True:
    print("\nREGISTRO DE ESTUDIANTES")
    print("1. Registrar estudiante")
    print("2. Consultar estudiantes")
    print("3. Modificar estudiante")
    print("4. Eliminar estudiante")
    print("5. Importar desde CSV")
    print("6. Estadística descriptiva")
    print("7. Salir")

    opcion = input("Ingrese una opción: ")

    if opcion == "1":
        registrar()
    elif opcion == "2":
        consultar()
    elif opcion == "3":
        modificar()
    elif opcion == "4":
        eliminar()
    elif opcion == "5":
        importar()
    elif opcion == "6":
        estadisticas()
    elif opcion == "7":
        print("Gracias por usar el programa")
        break
    else:
        print("Opción inválida")


