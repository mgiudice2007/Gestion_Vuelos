from .gestionVuelos import vuelos
from .gestionAsientos import mostrar_matriz, reservar_asiento, matrices_aviones
from .data import reservas, contador_reserva, destinos
from .consultas import sumarMillas, canjear_millas, restarMillas
from .validaciones import cargar_json


def crear_reserva(pasajero):
    print("\n--- NUEVA RESERVA ---")

    # 1. BUSCAR PASAJERO
    nombre = pasajero["nombre"]
    dni = pasajero["dni"]
    email = pasajero["email"]

    # SELECCIÓN DE VUELO
    print("\nSeleccione origen:\n")
    for i in range(len(destinos)):
        print(i, "-", destinos[i])

    while True:
        opcion = input("\nSeleccione origen: ").strip()
        if opcion.isdigit() and int(opcion) in range(len(destinos)):
            opcion = int(opcion)
            break
        print("Opción inválida, ingrese un número del 0 al", len(destinos) - 1)

    origen = destinos[opcion]

    if "ARGENTINA" in origen:
        pais_origen = "ARGENTINA"
    elif "ESPAÑA" in origen:
        pais_origen = "ESPAÑA"
    elif "CHINA" in origen:
        pais_origen = "CHINA"

    # Tipo de vuelo
    print("\nTipos de vuelo:\n")
    print("1. Vuelos con destino nacional")
    print("2. Vuelos con destino internacional\n")

    tipo = input("Seleccione una opción: ")

    while tipo not in ["1", "2"]:
        print("Opción inválida")
        tipo = input("Seleccione: ")

    print("\nVuelos disponibles:\n")

    pais_origen = origen.split(",")[1]

    # implementación de FILTER (vuelo es un dict: se accede por clave)
    vuelos_disponibles = list(filter(
        lambda vuelo: vuelo["origen"] == origen and (
            (tipo == "1" and vuelo["destino"].split(",")[1] == pais_origen and vuelo["destino"] != origen) or
            (tipo == "2" and vuelo["destino"].split(",")[1] != pais_origen)
        ),
        vuelos
    ))

    if len(vuelos_disponibles) == 0:
        print("No hay vuelos disponibles para esa selección.")
        return

    # implementación de MAP()
    def mostrar_vuelo(v):
        return f"{v['codigo']} | {v['origen']} → {v['destino']} | {v['fecha']['dia']}/{v['fecha']['mes']} | {v['horario']} hs"

    vuelos_mostrables = list(map(mostrar_vuelo, vuelos_disponibles))

    for i in range(len(vuelos_mostrables)):
        print(i, "-", vuelos_mostrables[i])

    while True:
        opcion = input("\nSeleccione vuelo: ").strip()
        if opcion.isdigit() and int(opcion) in range(len(vuelos_disponibles)):
            opcion = int(opcion)
            break
        print("Opción inválida, ingrese un número del 0 al", len(vuelos_disponibles) - 1)

    vuelo_elegido = vuelos_disponibles[opcion]

    for reserva in reservas:
        if reserva["id_vuelo"] == vuelo_elegido["codigo"] and str(reserva["dni"]) == str(dni):
            print("\nYa tenés una reserva para este vuelo.")
            input("Presione enter para continuar...")
            return

    # 5. ELEGIR ASIENTO
    # "avion" puede venir como string ("av4") en los vuelos precargados,
    # o como dict completo si lo creó crearVuelo() en gestionVuelos.py
    avion_id = vuelo_elegido["avion"]
    if isinstance(avion_id, dict):
        avion_id = avion_id.get("nroAvion")

    matriz = matrices_aviones[avion_id]
    mostrar_matriz(matriz)

    while True:
        entrada = input("\nSeleccione fila y columna (ej: 3,5): ")
        partes = entrada.split(",")

        if len(partes) != 2:
            print("Error: debe ingresar dos valores separados por coma (ej: 3,5)")
            continue

        try:
            fila = int(partes[0].strip())
            columna = int(partes[1].strip())
        except ValueError:
            print("Error: ambos valores deben ser números")
            continue

        if fila < 1 or columna < 1 or fila > 27 or columna > 7:
            print("Error: asiento fuera de rango. Ingrese otro.")
            continue

        if reservar_asiento(matriz, fila, columna):
            break

    # 6. ELEGIR EQUIPAJE
    tipo_equipaje = None

    while tipo_equipaje is None:
        print("\nSeleccione tipo de equipaje:")
        print("1. Sin equipaje")
        print("2. Equipaje de mano: $10.000")
        print("3. Equipaje bodega: $20.000")

        opcion = input("\nOpción: ")

        if opcion == "1":
            tipo_equipaje = "Sin equipaje"
        elif opcion == "2":
            tipo_equipaje = "Equipaje de mano"
        elif opcion == "3":
            tipo_equipaje = "Equipaje bodega"
        else:
            print("Opción inválida, intente nuevamente.")

    # 7. CALCULAR PRECIO
    recargos = {
        "Sin equipaje": 0,
        "Equipaje de mano": 10000,
        "Equipaje bodega": 20000
    }

    # utilización de función LAMBDA
    calcular_total = lambda base, equipaje: base + recargos[equipaje]

    if tipo == "1":
        precio_pasaje = 70000
    else:
        precio_pasaje = 140000

    precio_total = calcular_total(precio_pasaje, tipo_equipaje)

    # Se muestra el valor ANTES de preguntar el método de pago (millas) y antes del checkout (confirmar)
    print(f"\nValor de la reserva: ${precio_total}")

    while True:
        usar_millas = input("\n¿Desea usar millas? (s/n): ").lower()

        if usar_millas == "s":
            descuento = canjear_millas(pasajero)
            precio_total -= descuento
            break
        elif usar_millas == "n":
            break
        else:
            print("Entrada inválida, ingrese 's' o 'n'")

    if precio_total < 0:
        precio_total = 0

    # 8. MOSTRAR RESUMEN
    print("\n--- RESUMEN ---")
    print("Pasajero:", nombre)
    print("Vuelo:", vuelo_elegido["origen"], "→", vuelo_elegido["destino"])
    print("Asiento:", fila, "-", columna)
    print("Fecha:", vuelo_elegido["fecha"]["dia"], "/", vuelo_elegido["fecha"]["mes"])
    print("Hora:", vuelo_elegido["horario"])
    print("Equipaje:", tipo_equipaje)
    print("Total:", precio_total)

    while True:
        confirmar = input("\n¿Confirmar reserva? (s/n): ").lower()

        if confirmar == "s":
            break
        elif confirmar == "n":
            print("Reserva cancelada.")
            return
        else:
            print("Entrada inválida, ingrese 's' o 'n'")

    # 9. GUARDAR RESERVA
    id_reserva = contador_reserva[0]
    contador_reserva[0] += 1

    nueva_reserva = {
        "id_reserva": id_reserva,
        "id_vuelo": vuelo_elegido["codigo"],
        "nombre": nombre,
        "dni": dni,
        "fila": fila,
        "columna": columna,
        "dia": vuelo_elegido["fecha"]["dia"],
        "mes": vuelo_elegido["fecha"]["mes"],
        "equipaje": tipo_equipaje,
        "avion": avion_id,
        "tipo": tipo
    }

    reservas.append(nueva_reserva)

    cargar_json(
        "reservas.json",
        str(vuelo_elegido["codigo"]),
        nueva_reserva
    )

    sumarMillas(pasajero, vuelo_elegido)

    print("Reserva creada correctamente. Nº:", id_reserva)
    input("Presione enter para continuar...")


# ─────────────────────────────────────────────
# CANCELAR RESERVA
# ─────────────────────────────────────────────
def liberar_asiento(matriz, fila, columna):
    fila -= 1
    columna -= 1

    if matriz[fila][columna] == "R":
        matriz[fila][columna] = "D"
        return True

    return False


def cancelar_reserva(pasajero):

    while True:
        numero_reserva = input("\nIngrese número de reserva a cancelar (4 dígitos): ")

        if not numero_reserva.isdigit():
            print("Error: debe ingresar solo números.\n")
            continue

        if len(numero_reserva) != 4:
            print("Error: el número de reserva debe tener 4 dígitos.\n")
            continue

        numero_reserva = int(numero_reserva)
        break

    reserva_encontrada = None

    for reserva in reservas:
        if reserva["id_reserva"] == numero_reserva:
            reserva_encontrada = reserva
            break

    if reserva_encontrada is None:
        print("\nNo se encontró la reserva.")
        return

    if str(reserva_encontrada["dni"]) != str(pasajero["dni"]):
        print("\nNo podés cancelar una reserva que no te pertenece.")
        return

    reservas.remove(reserva_encontrada)
    print("\nReserva cancelada correctamente.")

    # Liberar asiento
    avion = reserva_encontrada["avion"]

    if isinstance(avion, dict):
        avion = avion.get("nroAvion")
    elif isinstance(avion, list):
        avion = avion[0]

    matriz = matrices_aviones[avion]
    fila = reserva_encontrada["fila"]
    columna = reserva_encontrada["columna"]

    liberar_asiento(matriz, fila, columna)

    # Restar Millas
    vuelo = reserva_encontrada["tipo"]
    restarMillas(pasajero, vuelo)