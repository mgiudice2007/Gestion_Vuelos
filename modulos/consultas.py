"""Consultas del cliente y del administrador, y manejo de millas."""
from .data import cargar, guardar, es_nacional
from .gestionPasajeros import mostrar_reserva
from .gestionVuelos import texto_vuelo, fecha_del_vuelo, validar_nroVuelo
from .validaciones import validar_dni

# Canje de millas: (millas que se usan, descuento en pesos)
OPCIONES_CANJE = [(100, 10000), (250, 30000), (500, 70000)]


# ─────────────────────────────────────────────
# MILLAS
# ─────────────────────────────────────────────

def millas_por_vuelo(vuelo):
    """Un vuelo nacional suma 100 millas y uno internacional, 500."""
    return 100 if es_nacional(vuelo["origen"], vuelo["destino"]) else 500


def sumarMillas(dni, vuelo):
    """Suma las millas que da el vuelo reservado y devuelve cuántas sumó."""
    pasajeros = cargar("pasajeros")
    millas = millas_por_vuelo(vuelo)
    pasajeros[dni]["millas"] += millas
    guardar("pasajeros", pasajeros)

    print("\nSe sumaron", millas, "millas.")
    return millas


def usarMillas(dni, millas):
    """Descuenta las millas canjeadas al confirmar el pago."""
    pasajeros = cargar("pasajeros")
    pasajeros[dni]["millas"] -= millas
    guardar("pasajeros", pasajeros)


def restarMillas(dni, reserva):
    """Al cancelar una reserva: se restan las millas que había sumado y se devuelven las que se canjearon."""
    pasajeros = cargar("pasajeros")
    millas = pasajeros[dni]["millas"] - reserva["millas_ganadas"] + reserva["millas_usadas"]
    pasajeros[dni]["millas"] = max(millas, 0)  # evita negativos
    guardar("pasajeros", pasajeros)

    print("\nSe restaron", reserva["millas_ganadas"], "millas por la cancelación.")
    if reserva["millas_usadas"] > 0:
        print("Se devolvieron", reserva["millas_usadas"], "millas que habías canjeado.")


def canjear_millas(dni):
    """Muestra las opciones de canje. Devuelve (millas a usar, descuento). Las millas se descuentan recién al pagar."""
    disponibles = cargar("pasajeros")[dni]["millas"]

    print("\n--- CANJE DE MILLAS ---")
    print("Millas disponibles:", disponibles, "\n")

    for i, (millas, descuento) in enumerate(OPCIONES_CANJE, start=1):
        print(f"{i}. ${descuento:,} de descuento ({millas} millas)".replace(",", "."))
    print("0. No canjear")

    while True:
        opcion = input("\nSeleccione opción: ").strip()

        if opcion == "0":
            return 0, 0

        if opcion in ["1", "2", "3"]:
            millas, descuento = OPCIONES_CANJE[int(opcion) - 1]

            if disponibles < millas:
                print("No tenés suficientes millas para esa opción.")
                continue

            return millas, descuento

        print("Opción inválida, intente nuevamente.")


def verMillas(dni):
    print("\nMillas acumuladas:", cargar("pasajeros")[dni]["millas"])


# ─────────────────────────────────────────────
# CONSULTAS DEL CLIENTE
# ─────────────────────────────────────────────

def MisReservas(dni):
    """Muestra todas las reservas del pasajero, ordenadas por fecha de vuelo."""
    reservas = cargar("reservas")
    vuelos = cargar("vuelos")

    # filter con lambda para quedarse solo con las reservas del pasajero
    propias = list(filter(lambda item: item[1]["dni"] == dni, reservas.items()))

    if len(propias) == 0:
        print("\nNo tenés reservas.")
        return

    # Ordena por fecha del vuelo (las de vuelos que ya no existen van al final)
    propias.sort(key=lambda item: fecha_del_vuelo(vuelos[item[1]["id_vuelo"]]).toordinal()
                 if item[1]["id_vuelo"] in vuelos else 10 ** 9)

    for nro, reserva in propias:
        mostrar_reserva(nro, reserva, vuelos)


def verDatos(dni):
    """Muestra los datos personales del pasajero."""
    pasajero = cargar("pasajeros")[dni]
    print("\n--- DATOS DEL PASAJERO ---")
    print("Nombre:", pasajero["nombre"])
    print("DNI:", dni)
    print("Email:", pasajero["email"])
    print("Millas:", pasajero["millas"])


# ─────────────────────────────────────────────
# CONSULTAS DEL ADMINISTRADOR
# ─────────────────────────────────────────────

def visualizarReservas():
    """Muestra todas las reservas de la aerolínea."""
    reservas = cargar("reservas")
    vuelos = cargar("vuelos")

    if not reservas:
        print("\nNo hay reservas.")
        return

    print("\nDatos de las reservas:")
    for nro, reserva in reservas.items():
        mostrar_reserva(nro, reserva, vuelos)


def visualizarVuelos():
    """Muestra los vuelos ordenados por fecha."""
    vuelos = cargar("vuelos")

    if not vuelos:
        print("\nNo hay vuelos programados.")
        return

    ordenados = sorted(vuelos.items(), key=lambda item: (fecha_del_vuelo(item[1]), item[1]["horario"]))

    # map para armar el texto de cada vuelo
    for linea in map(lambda item: texto_vuelo(item[0], item[1]) + f" | avión {item[1]['avion']}", ordenados):
        print(linea)


def pasajerosPorID():
    """Muestra los datos de un pasajero a partir de su DNI."""
    dni = input("\nIngrese el DNI (todo junto y sin puntos): ").strip()
    while not validar_dni(dni):
        dni = input("\nIngrese el DNI (todo junto y sin puntos): ").strip()

    pasajero = cargar("pasajeros").get(dni)

    if pasajero is None:
        print("\nNo se encontró un pasajero con ese DNI.")
        return

    print("\nPasajero:", pasajero["nombre"])
    print("DNI:", dni)
    print("Email:", pasajero["email"])
    print("Millas:", pasajero["millas"])


def pasajerosPorVuelo():
    """Muestra los pasajeros de un vuelo."""
    vuelos = cargar("vuelos")
    id_vuelo = validar_nroVuelo(vuelos)
    if id_vuelo is None:
        return

    print("\n" + texto_vuelo(id_vuelo, vuelos[id_vuelo]))

    reservas = cargar("reservas")
    del_vuelo = [(nro, r) for nro, r in reservas.items() if r["id_vuelo"] == id_vuelo]

    if not del_vuelo:
        print("No hay pasajeros para ese vuelo.")
        return

    for nro, r in del_vuelo:
        print(f"Reserva {nro} | {r['nombre']} | DNI {r['dni']} | asiento {r['fila']}-{r['columna']}")
