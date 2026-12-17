"""Mapa de asientos de cada vuelo: una matriz con "D" (disponible) y "R" (reservado)."""
from .data import cargar

COLUMNAS = 6  # Asientos por fila (A B C - D E F)


def crear_matriz(filas, columnas):
    """Crea una matriz con todos los asientos disponibles."""
    return [["D"] * columnas for _ in range(filas)]


def matriz_del_vuelo(id_vuelo):
    """Arma el mapa de asientos de un vuelo: el tamaño sale del avión y los ocupados, de sus reservas."""
    vuelos = cargar("vuelos")
    aviones = cargar("aviones")
    reservas = cargar("reservas")

    avion = aviones[vuelos[id_vuelo]["avion"]]
    filas = avion["cantAsientos"] // COLUMNAS
    matriz = crear_matriz(filas, COLUMNAS)

    for reserva in reservas.values():
        if reserva["id_vuelo"] == id_vuelo:
            reservar_asiento(matriz, reserva["fila"], reserva["columna"])

    return matriz


def mostrar_matriz(matriz):
    """Muestra la matriz de asientos de manera legible."""
    print("\n        " + "  ".join(str(c + 1) for c in range(len(matriz[0]))))

    for i in range(len(matriz)):
        print(f"{i + 1:3}     ", end="")
        for j in range(len(matriz[i])):
            print(f"{matriz[i][j]:2}", end=" ")
        print()

    print("\nD = disponible   R = reservado")


def reservar_asiento(matriz, fila, columna):
    """Marca un asiento como reservado. Devuelve False si no existe o ya estaba ocupado."""
    if fila < 1 or columna < 1 or fila > len(matriz) or columna > len(matriz[0]):
        return False

    if matriz[fila - 1][columna - 1] == "R":
        return False

    matriz[fila - 1][columna - 1] = "R"
    return True


def pedir_asiento(matriz):
    """Pide un asiento libre con el formato fila,columna (ej: 3,5) hasta que sea válido."""
    while True:
        partes = input("\nSeleccione fila y columna (ej: 3,5): ").split(",")

        if len(partes) != 2:
            print("Error: debe ingresar dos valores separados por coma (ej: 3,5)")
            continue

        try:
            fila = int(partes[0].strip())
            columna = int(partes[1].strip())
        except ValueError:
            print("Error: ambos valores deben ser números")
            continue

        if fila < 1 or columna < 1 or fila > len(matriz) or columna > len(matriz[0]):
            print(f"Error: el avión tiene {len(matriz)} filas y {len(matriz[0])} columnas.")
            continue

        if matriz[fila - 1][columna - 1] == "R":
            print("El asiento está ocupado, elija otro.")
            continue

        print("Asiento seleccionado correctamente.")
        return fila, columna
