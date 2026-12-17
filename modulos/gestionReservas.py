"""Reservas del cliente: crear (con resumen de compra y método de pago) y cancelar."""
from .consultas import sumarMillas, usarMillas, restarMillas, canjear_millas, MisReservas
from .data import cargar, guardar, destinos, pais_de
from .gestionAsientos import matriz_del_vuelo, mostrar_matriz, pedir_asiento
from .gestionVuelos import vuelo_disponible, texto_vuelo
from .validaciones import elegir_opcion, validar_sn

PRECIO_BASE = {"1": 70000, "2": 140000}  # 1 = nacional, 2 = internacional

EQUIPAJES = {
    1: ("Sin equipaje", 0),
    2: ("Equipaje de mano", 10000),
    3: ("Equipaje de bodega", 20000),
}


def pesos(monto):
    """70000 -> '$70.000'"""
    return f"${monto:,}".replace(",", ".")


def nuevo_numero_reserva(reservas):
    """El número de reserva es el siguiente al más alto que existe (empieza en 1000)."""
    return str(max([int(nro) for nro in reservas] + [999]) + 1)


# ─────────────────────────────────────────────
# CREAR RESERVA
# ─────────────────────────────────────────────

def elegir_vuelo():
    """Pide origen y tipo de vuelo y muestra los vuelos disponibles. Devuelve (id_vuelo, vuelo, tipo) o None."""

    # 1. ORIGEN desde una lista cerrada
    print("\nSeleccione origen:\n")
    for i in range(len(destinos)):
        print(f"{i + 1}. {destinos[i]}")
    origen = destinos[elegir_opcion(list(range(1, len(destinos) + 1))) - 1]
    pais_origen = pais_de(origen)

    # 2. TIPO DE VUELO
    print("\nTipos de vuelo:\n")
    print("1. Vuelos con destino nacional")
    print("2. Vuelos con destino internacional")
    tipo = str(elegir_opcion([1, 2]))

    # 3. VUELOS DISPONIBLES: implementación de FILTER con lambda
    vuelos = cargar("vuelos")
    disponibles = list(filter(
        lambda item: item[1]["origen"] == origen
        and vuelo_disponible(item[1])
        and ((tipo == "1" and pais_de(item[1]["destino"]) == pais_origen)
             or (tipo == "2" and pais_de(item[1]["destino"]) != pais_origen)),
        vuelos.items(),
    ))

    if len(disponibles) == 0:
        print("\nNo hay vuelos disponibles para esa selección.")
        return None

    disponibles.sort(key=lambda item: (item[1]["fecha"]["anio"], item[1]["fecha"]["mes"], item[1]["fecha"]["dia"]))

    # implementación de MAP para armar el texto de cada vuelo
    print("\nVuelos disponibles:\n")
    for i, texto in enumerate(map(lambda item: texto_vuelo(item[0], item[1]), disponibles), start=1):
        print(f"{i}. {texto}")

    id_vuelo, vuelo = disponibles[elegir_opcion(list(range(1, len(disponibles) + 1))) - 1]
    return id_vuelo, vuelo, tipo


def elegir_equipaje():
    print("\nSeleccione tipo de equipaje:\n")
    for opcion, (nombre, recargo) in EQUIPAJES.items():
        print(f"{opcion}. {nombre}" + (f": {pesos(recargo)}" if recargo else ""))
    return EQUIPAJES[elegir_opcion(list(EQUIPAJES))]


def pagar(total):
    """Pide el método de pago. Devuelve el nombre del método, o None si el pago no se pudo hacer."""
    print("\nMétodos de pago:\n")
    print("1. Dinero en cuenta")
    print("2. QR Mercado Pago")
    metodo = elegir_opcion([1, 2])

    if metodo == 1:
        while True:
            try:
                saldo = float(input("Ingrese el saldo disponible en su cuenta: $").replace(".", "").replace(",", "."))
                break
            except ValueError:
                print("Ingrese un monto válido.")

        if saldo < total:
            print("Saldo insuficiente.")
            return None

        print("Pago realizado correctamente.")
        return "Dinero en cuenta"

    print("\nQR generado. Escanealo con la app de Mercado Pago.")
    input("Presione ENTER cuando el pago haya sido realizado...")
    print("Pago acreditado.")
    return "QR Mercado Pago"


def crear_reserva(dni):
    print("\n--- NUEVA RESERVA ---")

    pasajero = cargar("pasajeros")[dni]

    eleccion = elegir_vuelo()
    if eleccion is None:
        input("Presione enter para continuar...")
        return
    id_vuelo, vuelo, tipo = eleccion

    # Una persona no puede tener dos reservas en el mismo vuelo
    reservas = cargar("reservas")
    if any(r["id_vuelo"] == id_vuelo and r["dni"] == dni for r in reservas.values()):
        print("\nYa tenés una reserva para este vuelo.")
        input("Presione enter para continuar...")
        return

    # ELEGIR ASIENTO en la matriz del avión
    matriz = matriz_del_vuelo(id_vuelo)
    mostrar_matriz(matriz)
    fila, columna = pedir_asiento(matriz)

    # EQUIPAJE
    equipaje, recargo = elegir_equipaje()

    # PRECIO: función LAMBDA para calcular el total
    calcular_total = lambda base, extra: base + extra
    total = calcular_total(PRECIO_BASE[tipo], recargo)

    # MILLAS
    millas_usadas, descuento = 0, 0
    if validar_sn("\n¿Desea usar sus millas? (s/n): "):
        millas_usadas, descuento = canjear_millas(dni)
    total = max(total - descuento, 0)

    # RESUMEN DE COMPRA antes de pagar
    print("\n--- RESUMEN DE COMPRA ---")
    print("Pasajero:", pasajero["nombre"])
    print(texto_vuelo(id_vuelo, vuelo))
    print("Asiento: fila", fila, "- columna", columna)
    print("Equipaje:", equipaje)
    print("Pasaje:", pesos(PRECIO_BASE[tipo]))
    if recargo:
        print("Recargo por equipaje:", pesos(recargo))
    if descuento:
        print(f"Descuento por millas: -{pesos(descuento)} ({millas_usadas} millas)")
    print("Total a pagar:", pesos(total))

    if not validar_sn("\n¿Confirmar reserva? (s/n): "):
        print("Reserva cancelada. No se cobró nada.")
        return

    metodo_pago = pagar(total)
    if metodo_pago is None:
        print("No se pudo completar la reserva.")
        return

    # GUARDAR RESERVA (se vuelve a leer por si cambió algo mientras se pagaba)
    reservas = cargar("reservas")
    if matriz_del_vuelo(id_vuelo)[fila - 1][columna - 1] == "R":
        print("Ese asiento se acaba de ocupar. Vuelva a intentarlo.")
        return

    if millas_usadas:
        usarMillas(dni, millas_usadas)
    millas_ganadas = sumarMillas(dni, vuelo)

    numero = nuevo_numero_reserva(reservas)
    reservas[numero] = {
        "id_vuelo": id_vuelo,
        "nombre": pasajero["nombre"],
        "dni": dni,
        "fila": fila,
        "columna": columna,
        "equipaje": equipaje,
        "precio": total,
        "metodo_pago": metodo_pago,
        "millas_usadas": millas_usadas,
        "millas_ganadas": millas_ganadas,
    }
    guardar("reservas", reservas)

    print("\nReserva creada correctamente. Número de reserva:", numero)
    input("Presione enter para continuar...")


# ─────────────────────────────────────────────
# CANCELAR RESERVA
# ─────────────────────────────────────────────

def cancelar_reserva(dni):
    MisReservas(dni)

    numero = input("\nIngrese el número de reserva a cancelar (0 para volver): ").strip()
    if numero == "0":
        return

    reservas = cargar("reservas")
    reserva = reservas.get(numero)

    if reserva is None:
        print("\nNo se encontró la reserva.")
        return

    if reserva["dni"] != dni:
        print("\nNo podés cancelar una reserva que no te pertenece.")
        return

    vuelo = cargar("vuelos").get(reserva["id_vuelo"])
    if vuelo and not vuelo_disponible(vuelo):
        print("\nEse vuelo ya salió: la reserva no se puede cancelar.")
        return

    if not validar_sn(f"¿Seguro que querés cancelar la reserva {numero}? (s/n): "):
        return

    del reservas[numero]  # al borrar la reserva, el asiento vuelve a quedar libre
    guardar("reservas", reservas)
    restarMillas(dni, reserva)

    print("\nReserva cancelada correctamente.")
    input("Presione enter para continuar...")
