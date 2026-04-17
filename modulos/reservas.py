from vuelos import vuelos
from asientos import mostrar_matriz, reservar_asiento, matrices_aviones
from consultas import *
from data import reservas, contador_reserva, destinos
from consultas import sumarMillas, canjear_millas

def crear_reserva(pasajero):
    print("\n--- NUEVA RESERVA ---")

    # 1. BUSCAR PASAJERO
    nombre = pasajero [0]
    dni = pasajero[1]
    email = pasajero[2]

    #SELECCIÓN DE VUELO
    # 1. Elegir origen desde lista cerrada
    print("\nSeleccione origen:")
    for i in range(len(destinos)):
        print(i, "-", destinos[i])
                
    opcion = int(input("\nSeleccione origen: "))
    origen = destinos[opcion]
            
    if "ARGENTINA" in origen:
        pais_origen = "ARGENTINA"
    elif "ESPAÑA" in origen:
        pais_origen = "ESPAÑA"
    elif "CHINA" in origen:
        pais_origen = "CHINA"
            
    #Tipo de vuelo
    print("\nTipos de vuelo:\n")
    print("1. Vuelos con destino nacional")
    print("2. Vuelos con destino internacional\n")

    tipo = input("Seleccione una opción: ")

    while tipo not in ["1", "2"]:
        print("Opción inválida")
        tipo = input("Seleccione: ")
        
    print("\nVuelos disponibles:\n")

    #implementación de FILTER
    pais_origen = origen.split(",")[1]
    vuelos_disponibles = list(filter(
    lambda vuelo: vuelo[1] == origen and (
        (tipo == "1" and vuelo[2].split(",")[1] == pais_origen and vuelo[2] != origen) or
        (tipo == "2" and vuelo[2].split(",")[1] != pais_origen)
    ),
    vuelos
))
                    
    if len(vuelos_disponibles) == 0:
       print("No hay vuelos disponibles para esa selección.")
       return
   
    #implementación de MAP()
    def mostrar_vuelo(v):
        return f"{v[0]} | {v[1]} → {v[2]} | {v[3]}/{v[4]} | {v[5]} hs"

    vuelos_mostrables = list(map(mostrar_vuelo, vuelos_disponibles))

    for i in range(len(vuelos_mostrables)):
        print(i, "-", vuelos_mostrables[i])

    opcion = int(input("\nSeleccione vuelo: "))

    while opcion < 0 or opcion >= len(vuelos_disponibles):
        print("Opción inválida")
        opcion = int(input("Seleccione vuelo: "))

    vuelo_elegido = vuelos_disponibles[opcion] 
    
    # 5. ELEGIR ASIENTO
    matriz = matrices_aviones[vuelo_elegido[6]]
    mostrar_matriz(matriz)
    
    while True:
        entrada = input("Seleccione fila y columna (ej: 3,5): ")
        fila, columna = entrada.split(",")
        fila = int(fila)
        columna = int(columna)

        if reservar_asiento(matriz, fila, columna):
            break
        else:
            print("Asiento ocupado, elija otro.")

    # 6. ELEGIR EQUIPAJE
    tipo_equipaje = None

    while tipo_equipaje is None:
        print("\nSeleccione tipo de equipaje:")
        print("1. Sin equipaje")
        print("2. Equipaje de mano")
        print("3. Equipaje bodega")

        opcion = input("Opción: ")

        if opcion == "1":
            tipo_equipaje = "Sin equipaje"
        elif opcion == "2":
            tipo_equipaje = "Equipaje de mano"
        elif opcion == "3":
            tipo_equipaje = "Equipaje bodega"
        else:
            print("Opción inválida, intente nuevamente")

    # 7. CALCULAR PRECIO
    recargos = {
        "Sin equipaje": 0,
        "Equipaje de mano": 10000,
        "Equipaje bodega": 20000
    }

    #utilización de función LAMBDA 

    calcular_total = lambda base, equipaje: base + recargos[equipaje] 

    if tipo == "1":
            precio_pasaje = 70000
    else:
        precio_pasaje = 140000

    precio_total = calcular_total(precio_pasaje, tipo_equipaje)
    
    usar_millas = input("¿Desea usar millas? (si/no): ").lower()

    if usar_millas == "si":
        descuento = canjear_millas(pasajero)
        precio_total -= descuento

    if precio_total < 0:
        precio_total = 0

    # 8. MOSTRAR RESUMEN
    print("\n--- RESUMEN ---")
    print("Pasajero:", nombre)
    print("Vuelo:", vuelo_elegido[1], "→", vuelo_elegido[2])
    print("Asiento:", fila, "-", columna)
    print("Fecha:", vuelo_elegido[3], "/", vuelo_elegido[4])
    print("Hora:", vuelo_elegido[5])
    print("Equipaje:", tipo_equipaje)
    print("Total:", precio_total)


    confirmar = input("¿Confirmar reserva? (si/no): ").lower()

    if confirmar != "si":
        print("Reserva cancelada.")
        return

    # 9. GUARDAR RESERVA
    id_reserva = contador_reserva[0]
    contador_reserva[0] += 1

    nueva_reserva = [
        id_reserva,
        vuelo_elegido[0],
        nombre,
        dni,
        fila,
        columna,
        vuelo_elegido[3],
        vuelo_elegido[4],
        tipo_equipaje,
        vuelo_elegido[6]  
    ]


    reservas.append(nueva_reserva)
    
    sumarMillas(pasajero, vuelo_elegido)

    print("Reserva creada correctamente. Nº:", id_reserva)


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

def cancelar_reserva():
    numero_reserva = int(input("Ingrese número de reserva a cancelar: "))

    reserva_encontrada = None

    for reserva in reservas:
        if reserva[0] == numero_reserva:
            reserva_encontrada = reserva
            break

    if reserva_encontrada is None:
        print("No se encontró la reserva.")
        return

    reservas.remove(reserva_encontrada)


    # Liberar asiento
    avion = reserva_encontrada[9]

    if isinstance(avion, list):
        avion = avion[0]

    matriz = matrices_aviones[avion]
    fila = reserva_encontrada[4]
    columna = reserva_encontrada[5]

    liberar_asiento(matriz, fila, columna)

    print("Reserva cancelada correctamente.")