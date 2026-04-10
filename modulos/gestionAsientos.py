FILAS = 27
COLUMNAS = 7

def crear_matriz(filas, columnas):
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append("D")
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    print("\nMATRIZ DE ASIENTOS")
    print("   ", end="")

    for j in range(COLUMNAS):
        print(j + 1, end=" ")
    print()

    for i in range(FILAS):
        print(i + 1, end="  ")
        for j in range(COLUMNAS):
            print(matriz[i][j], end=" ")
        print()

def reservar_asiento(matriz, fila, columna):
    if matriz[fila][columna] == "D":
        matriz[fila][columna] = "R"
        print("Asiento reservado correctamente")
    else:
        print("Ese asiento ya está reservado")

avion = crear_matriz(FILAS, COLUMNAS)

mostrar_matriz(avion)

seguir = "si"

while seguir == "si":
    fila = int(input("Ingrese la fila que quiere reservar: "))
    columna = int(input("Ingrese el asiento que quiere reservar: "))

    if fila >= 1 and fila <= FILAS and columna >= 1 and columna <= COLUMNAS:
        reservar_asiento(avion, fila - 1, columna - 1)
    else:
        print("Fila o asiento incorrecto")

    mostrar_matriz(avion)

    seguir = input("Quiere reservar otro asiento? (si/no): ")