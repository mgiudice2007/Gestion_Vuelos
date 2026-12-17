"""Programación de vuelos (administrador): crear, modificar, eliminar y contar vuelos."""
import calendar
import random
from datetime import date
from functools import reduce

from .data import cargar, guardar, destinos, es_nacional
from .validaciones import elegir_opcion, pedir_entero, validar_sn

# Horarios posibles para programar vuelos
horarios = ["08:30", "12:30", "20:30", "23:30"]


# ─────────────────────────────────────────────
# FUNCIONES AUXILIARES
# ─────────────────────────────────────────────

def fecha_del_vuelo(vuelo):
    """Devuelve la fecha del vuelo como date."""
    f = vuelo["fecha"]
    return date(f["anio"], f["mes"], f["dia"])


def vuelo_disponible(vuelo):
    """Un vuelo se puede reservar si todavía no salió (los de hoy ya no se venden)."""
    return fecha_del_vuelo(vuelo) > date.today()


def texto_vuelo(id_vuelo, vuelo):
    """Una línea con los datos del vuelo, para mostrar en listas."""
    f = vuelo["fecha"]
    return f"Vuelo {id_vuelo} | {vuelo['origen']} → {vuelo['destino']} | {f['dia']:02}/{f['mes']:02}/{f['anio']} {vuelo['horario']} hs"


def validar_nroVuelo(vuelos):
    """Pide un número de vuelo de 4 dígitos que exista. Devuelve None si se ingresa 0 para volver."""
    while True:
        nroVuelo = input("\nIngrese el número de vuelo (0 para volver): ").strip()

        if nroVuelo == "0":
            return None

        if not nroVuelo.isdigit() or len(nroVuelo) != 4:
            print("El número de vuelo debe tener 4 dígitos.")
            continue

        if nroVuelo not in vuelos:
            print("El vuelo ingresado no existe.")
            continue

        return nroVuelo


def mostrar_opciones(lista):
    """Muestra una lista numerada y devuelve los números válidos."""
    for i in range(len(lista)):
        print(f"{i + 1}. {lista[i]}")
    return list(range(1, len(lista) + 1))


def presentacion_programacion_vuelos():
    """Presenta la plataforma de programación de vuelos."""
    print("\n---------SISTEMA DE PROGRAMACIÓN DE VUELOS---------------\n")
    print("El sistema te guía mostrando solo opciones válidas según las reglas operativas.\n")
    print("• Cada avión puede hacer un solo vuelo por día y horario.")
    print("• Domingos: no se programan vuelos. Aviones en MANTENIMIENTO.\n")


def seleccion_OrigenDestino():
    """Pide al administrador el origen y el destino del vuelo."""
    listaDestinos = list(destinos)

    print("\n------SELECCIÓN DE ORIGEN----\n")
    eleccion = elegir_opcion(mostrar_opciones(listaDestinos))
    origen = listaDestinos.pop(eleccion - 1)  # el origen no puede ser también el destino

    print("\n------SELECCIÓN DE DESTINO----\n")
    eleccion = elegir_opcion(mostrar_opciones(listaDestinos))
    destino = listaDestinos[eleccion - 1]

    return origen, destino


def seleccion_horario():
    """Pide uno de los horarios posibles."""
    print("\n------SELECCIÓN DE HORARIO----\n")
    eleccion = elegir_opcion(mostrar_opciones(horarios))
    return horarios[eleccion - 1]


def tipo_vuelo(origen, destino):
    """El tipo de vuelo depende de si sale y llega al mismo país."""
    return "nacional" if es_nacional(origen, destino) else "internacional"


def Asignacion_FechaVuelo():
    """Pide la fecha del vuelo: no puede ser un día que ya pasó ni un domingo.
    El año se calcula solo: si ese día ya pasó este año, es el del año que viene."""
    hoy = date.today()

    while True:
        mes = pedir_entero("\nIngrese el mes del viaje (1-12): ", 1, 12)
        anio = hoy.year if mes >= hoy.month else hoy.year + 1

        print()
        print(calendar.month(anio, mes))  # muestra el calendario del mes

        _, dias_en_mes = calendar.monthrange(anio, mes)
        dia = pedir_entero("Ingrese el día del viaje: ", 1, dias_en_mes)

        fecha = date(anio, mes, dia)

        if fecha <= hoy:
            print("No se puede programar un vuelo para hoy o un día que ya pasó.")
            continue

        if fecha.weekday() == 6:
            print("No se puede programar un vuelo en domingo: el avión está en mantenimiento.")
            continue

        print(f"Fecha válida seleccionada: {dia:02}/{mes:02}/{anio}\n")
        return {"dia": dia, "mes": mes, "anio": anio}


def aviones_por_tipo(tipoVuelo):
    """Devuelve los aviones que se usan para ese tipo de vuelo (nacional o internacional)."""
    aviones = cargar("aviones")
    return [nro for nro, avion in aviones.items() if avion["tipoUso"] == tipoVuelo]


def asignacion_avion(tipoVuelo, fecha, horario, id_vuelo_actual=None):
    """Busca un avión libre para ese tipo de vuelo, día y horario. Devuelve None si no hay ninguno."""
    vuelos = cargar("vuelos")

    for avion in aviones_por_tipo(tipoVuelo):
        ocupado = False

        for id_vuelo, vuelo in vuelos.items():
            if id_vuelo == id_vuelo_actual:
                continue  # al modificar un vuelo, su propio avión no cuenta como ocupado
            if vuelo["avion"] == avion and vuelo["fecha"] == fecha and vuelo["horario"] == horario:
                ocupado = True
                break

        if not ocupado:
            return avion

    return None


def mostrar_resumen(id_vuelo, vuelo, titulo):
    f = vuelo["fecha"]
    print(f"\n-------- {titulo} --------\n")
    print("NÚMERO DE VUELO:", id_vuelo)
    print("ORIGEN:", vuelo["origen"])
    print("DESTINO:", vuelo["destino"])
    print("TIPO:", vuelo["tipo"])
    print(f"FECHA: {f['dia']:02}/{f['mes']:02}/{f['anio']}")
    print("HORARIO:", vuelo["horario"])
    print("AVIÓN ASIGNADO:", vuelo["avion"])
    print("\n--------------------------\n")


# ─────────────────────────────────────────────
# FUNCIONES DEL ADMINISTRADOR
# ─────────────────────────────────────────────

def crearVuelo():
    """Crea un vuelo y lo guarda en vuelos.json"""
    presentacion_programacion_vuelos()

    origen, destino = seleccion_OrigenDestino()
    tipo = tipo_vuelo(origen, destino)

    while True:
        fecha = Asignacion_FechaVuelo()
        horario = seleccion_horario()
        avion = asignacion_avion(tipo, fecha, horario)

        if avion is not None:
            break

        print("Todos los aviones están ocupados para esa fecha y horario. Elija otra.")

    vuelos = cargar("vuelos")

    # Número de vuelo aleatorio de 4 dígitos que no esté usado
    id_vuelo = str(random.randint(1000, 9999))
    while id_vuelo in vuelos:
        id_vuelo = str(random.randint(1000, 9999))

    vuelo = {
        "tipo": tipo,
        "origen": origen,
        "destino": destino,
        "fecha": fecha,
        "horario": horario,
        "avion": avion,
    }

    vuelos[id_vuelo] = vuelo
    guardar("vuelos", vuelos)

    mostrar_resumen(id_vuelo, vuelo, "RESUMEN")
    print("¡El vuelo se guardó exitosamente!")


def modificarVuelo():
    """Permite cambiar la fecha o el horario de un vuelo. El avión se vuelve a asignar según disponibilidad."""
    vuelos = cargar("vuelos")
    id_vuelo = validar_nroVuelo(vuelos)
    if id_vuelo is None:
        return

    vuelo = vuelos[id_vuelo]
    mostrar_resumen(id_vuelo, vuelo, "VUELO ACTUAL")

    print("¿Qué dato quiere modificar?\n")
    print("1. Fecha")
    print("2. Horario")
    dato = elegir_opcion([1, 2])

    fecha = Asignacion_FechaVuelo() if dato == 1 else vuelo["fecha"]
    horario = seleccion_horario() if dato == 2 else vuelo["horario"]

    avion = asignacion_avion(vuelo["tipo"], fecha, horario, id_vuelo)

    if avion is None:
        print("No se pudo modificar: todos los aviones están en uso para esa fecha y horario.")
        return

    # Si cambia el avión y ya hay pasajeros, sus asientos tienen que existir en el avión nuevo
    if avion != vuelo["avion"]:
        reservas = cargar("reservas")
        asientos = cargar("aviones")[avion]["cantAsientos"]
        if any(r["id_vuelo"] == id_vuelo and r["fila"] * 6 > asientos for r in reservas.values()):
            print("No se pudo modificar: el único avión libre es más chico y no entran los pasajeros.")
            return

    vuelo["fecha"] = fecha
    vuelo["horario"] = horario
    vuelo["avion"] = avion
    guardar("vuelos", vuelos)

    mostrar_resumen(id_vuelo, vuelo, "VUELO MODIFICADO")
    print("El vuelo se modificó con éxito.")


def eliminarVuelo():
    """Elimina un vuelo. Si tiene reservas, se avisa y se cancelan junto con el vuelo."""
    vuelos = cargar("vuelos")
    id_vuelo = validar_nroVuelo(vuelos)
    if id_vuelo is None:
        return

    print(texto_vuelo(id_vuelo, vuelos[id_vuelo]))

    reservas = cargar("reservas")
    del_vuelo = [nro for nro, r in reservas.items() if r["id_vuelo"] == id_vuelo]

    if del_vuelo:
        print(f"\nAtención: este vuelo tiene {len(del_vuelo)} reserva(s), que también se van a cancelar.")

    if not validar_sn("¿Confirma que quiere eliminar el vuelo? (s/n): "):
        print("No se eliminó el vuelo.")
        return

    for nro in del_vuelo:
        del reservas[nro]

    del vuelos[id_vuelo]
    guardar("reservas", reservas)
    guardar("vuelos", vuelos)
    print("Vuelo eliminado correctamente.")


# Implementación de filter y reduce
def contar_vuelos_por_mes():
    """Cuenta cuántos vuelos hay programados en un mes."""
    mes = pedir_entero("\nIngrese el mes (1-12): ", 1, 12)
    vuelos = cargar("vuelos")

    vuelos_del_mes = list(filter(lambda vuelo: vuelo["fecha"]["mes"] == mes, vuelos.values()))
    total = reduce(lambda acumulado, vuelo: acumulado + 1, vuelos_del_mes, 0)

    print(f"\nVuelos programados en el mes {mes}: {total}\n")
