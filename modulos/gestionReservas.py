from .gestionAsientos import  reservar_asiento, liberar_asiento
from .consultas import sumarMillas, canjear_millas, restarMillas
from .gestionAsientos import cargar_matrices_aviones, reservar_asiento, liberar_asiento, guardar_aviones, mostrar_matriz_avion
from .gestionVuelos import cargar_vuelos
# ─────────────────────────────────────────────
# AVIONES (PERSISTENCIA)
# ─────────────────────────────────────────────

aviones = cargar_matrices_aviones()


# ─────────────────────────────────────────────
# RESERVAS
# ─────────────────────────────────────────────

def cargar_reservas():
    reservas = {}

    try:
        with open("data/reservas.txt", "r", encoding="utf-8") as f:
            for linea in f:
                if not linea.strip():
                    continue

                partes = linea.strip().split(";")

                reservas[partes[0]] = {
                    "id_vuelo": partes[1],
                    "nombre": partes[2],
                    "dni": partes[3],
                    "fila": int(partes[4]),
                    "columna": int(partes[5]),
                    "dia": partes[6],
                    "mes": partes[7],
                    "equipaje": partes[8],
                    "avion": partes[9],
                    "tipo": partes[10]
                }
    except FileNotFoundError:
        return {}

    return reservas


def guardar_reservas(reservas):
    with open("data/reservas.txt", "w", encoding="utf-8") as f:
        for id_reserva, r in reservas.items():
            f.write(";".join([
                str(id_reserva),
                str(r["id_vuelo"]),
                r["nombre"],
                r["dni"],
                str(r["fila"]),
                str(r["columna"]),
                str(r["dia"]),
                str(r["mes"]),
                r["equipaje"],
                str(r["avion"]),
                str(r["tipo"])
            ]) + "\n")


def cargar_contador():
    try:
        with open("data/contador.txt", "r", encoding="utf-8") as f:
            _, valor = f.readline().strip().split("=")
            return int(valor)
    except:
        return 1010


def guardar_contador(valor):
    with open("data/contador.txt", "w", encoding="utf-8") as f:
        f.write(f"contador_reserva={valor}")


# ─────────────────────────────────────────────
# ESTADO EN MEMORIA
# ─────────────────────────────────────────────

reservas = cargar_reservas()

destinos = [
    "BUENOS AIRES, ARGENTINA",
    "MENDOZA, ARGENTINA",
    "SANTA CRUZ, ARGENTINA",
    "MADRID, ESPAÑA",
    "PEKÍN, CHINA",
    "ROMA, ITALIA",
    "LYON, FRANCIA",
    "BOGOTA, COLOMBIA",
    "CARACAS, VENEZUELA"
]





# ─────────────────────────────────────────────
# CREAR RESERVA
# ─────────────────────────────────────────────

def crear_reserva(dni_pasajero, pasajero):
    global reservas, aviones

    print("\n--- NUEVA RESERVA ---")

    nombre = pasajero[1]

    print("\nSeleccione origen:\n")
    for i in range(len(destinos)):
        print(f"{i} - {destinos[i]}")

    while True:
        opcion = input("\nSeleccione origen: ").strip()
        if opcion.isdigit() and int(opcion) in range(len(destinos)):
            opcion = int(opcion)
            break
        print("Opción inválida")

    origen = destinos[opcion]
    pais_origen = origen.split(",")[1].strip()

    tipo = input("\nTipo (1 Nacional / 2 Internacional): ")
    while tipo not in ["1", "2"]:
        tipo = input("Seleccione: ")

    vuelos_disponibles = {}
    vuelos = cargar_vuelos()

    for id_vuelo, datos in vuelos.items():
        if datos["origen"].strip().lower() == origen.strip().lower():
            destino_pais = datos["destino"].split(",")[1].strip()

            if (tipo == "1" and destino_pais == pais_origen) or \
               (tipo == "2" and destino_pais != pais_origen):
                vuelos_disponibles[id_vuelo] = datos

    if not vuelos_disponibles:
        print("No hay vuelos.")
        return

    lista_ids = list(vuelos_disponibles.keys())

    for i, id_vuelo in enumerate(lista_ids):
        v = vuelos_disponibles[id_vuelo]
        print(f"{i} - Vuelo {id_vuelo} | {v['origen']} → {v['destino']}")

    while True:
        opcion = input("Seleccione vuelo: ")
        if opcion.isdigit() and int(opcion) in range(len(lista_ids)):
            id_vuelo_elegido = lista_ids[int(opcion)]
            vuelo_elegido = vuelos_disponibles[id_vuelo_elegido]
            break

    for r in reservas.values():
        if r["id_vuelo"] == id_vuelo_elegido and r["dni"] == dni_pasajero:
            print("Ya tenés reserva en este vuelo.")
            return

    id_avion = vuelo_elegido["avion"]

    matriz = aviones[id_avion]

    mostrar_matriz_avion(matriz)

    while True:
        try:
            entrada = input("Fila,Columna: ")
            f, c = entrada.split(",")

            fila = int(f)
            columna = int(c)

            if fila < 1 or fila > len(matriz):
                print("Fila fuera de rango.")
                continue

            if columna < 1 or columna > len(matriz[0]):
                print("Columna fuera de rango.")
                continue

            if matriz[fila - 1][columna - 1] == "R":
                print("Asiento ocupado.")
                continue
            
            if matriz[fila - 1][columna - 1] == "D":
                print("Asiento seleccionado correctamente")
                break

        except:
            print("Formato inválido. Ejemplo: 5,3")

    print("\nEquipaje:")
    print("1 - Sin equipaje")
    print("2 - Equipaje de mano $10.000")
    print("3 - Equipaje de bodega $20.000")

    op = input("Opción: ")

    equipaje = {
        "1": "Sin equipaje",
        "2": "Equipaje de mano",
        "3": "Equipaje de bodega"
    }.get(op, "Sin equipaje")

    precio = 70000 if tipo == "1" else 140000

    if equipaje == "Equipaje de mano":
        precio += 10000
    elif equipaje == "Equipaje de bodega":
        precio += 20000

    while True:
        usar = input("¿Desea usar sus millas? (s/n): ").strip().lower()

        if usar in ["s", "n"]:
            break

        print("Ingrese únicamente 's' o 'n'.")

    if usar == "s":
        desc = canjear_millas(dni_pasajero)
        
        precio -= desc
        
    input("Presione enter para continuar...")
    
    if precio < 0:
        precio = 0

    print("\n--- RESUMEN DE COMPRA ---")
    print("Pasajero:", nombre)
    print("Vuelo:", id_vuelo_elegido)
    print("Asiento:", fila, "-", columna)
    print("Equipaje:", equipaje)
    print("Total a pagar: $", precio)
    
    while True:
        confirmar = input("\n¿Confirmar reserva? (s/n): ").strip().lower()

        if confirmar in ["s", "n"]:
            break

        print("Ingrese únicamente 's' o 'n'.")
        
    if confirmar == "n":
        print("Reserva cancelada.")
        return
    
    if confirmar == "s":
            
        print("\nMétodos de pago")
        print("1 - Dinero en cuenta")
        print("2 - QR Mercado Pago")

        metodo = input("Seleccione método: ")

        if metodo == "1":
            saldo = float(input("Ingrese saldo disponible: "))

            if saldo < precio:
                print("Saldo insuficiente.")
                return

            print("Pago realizado correctamente.")

        elif metodo == "2":
            print("\nQR generado.")
            input("Presione ENTER cuando el pago haya sido realizado...")
            print("Pago acreditado.")

        else:
            print("Método inválido.")
            return


        reservar_asiento(matriz, fila, columna)

        aviones[id_avion] = matriz
        guardar_aviones(aviones)

        contador = cargar_contador()

        nueva = {
            "id_vuelo": id_vuelo_elegido,
            "nombre": nombre,
            "dni": dni_pasajero,
            "fila": fila,
            "columna": columna,
            "dia": vuelo_elegido["dia"],
            "mes": vuelo_elegido["mes"],
            "anio": vuelo_elegido["anio"],
            "equipaje": equipaje,
            "avion": id_avion,
            "tipo": tipo
        }

        reservas[str(contador)] = nueva

        guardar_reservas(reservas)
        guardar_contador(contador + 1)

        sumarMillas(dni_pasajero, vuelo_elegido)

        print("\nReserva creada correctamente.")
        print("Número de reserva:", contador)

# ─────────────────────────────────────────────
# CANCELAR
# ─────────────────────────────────────────────

def cancelar_reserva(dni_pasajero, pasajero):
    global reservas, aviones

    numero = input("Número reserva: ")

    reserva = reservas.get(numero)

    if not reserva:
        print("No existe")
        return

    if reserva["dni"] != dni_pasajero:
        print("No es tuya")
        return

    id_avion = reserva["avion"]
    matriz = aviones[id_avion]

    liberar_asiento(matriz, reserva["fila"], reserva["columna"])

    aviones[id_avion] = matriz
    guardar_aviones(aviones)

    del reservas[numero]
    guardar_reservas(reservas)

    restarMillas(dni_pasajero, reserva["tipo"])

    print("Cancelada")