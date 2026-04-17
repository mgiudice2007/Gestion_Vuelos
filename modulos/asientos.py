import random

def crear_matriz():
    matriz = []
    for i in range(27):
        fila = []
        for j in range(7):
            if random.randint(0, 1) == 0:
                fila.append("D")
            else:
                fila.append("R")
        matriz.append(fila)
    return matriz


def mostrar_matriz(matriz):
    print("\n      1  2  3  4  5  6  7")

    for i in range(27):
        print(f"{i + 1:3}   ", end="")

        for j in range(7):
            print(f"{matriz[i][j]:2}", end=" ")

        print()


def reservar_asiento(matriz, fila, columna):
    fila -= 1
    columna -= 1

    if 0 <= fila < 27 and 0 <= columna < 7:
        if matriz[fila][columna] == "D":
            matriz[fila][columna] = "R"
            return True
    return False

#se crea una matriz por avión
matrices_aviones = {
    "av1": crear_matriz(),
    "av2": crear_matriz(),
    "av3": crear_matriz(),
    "av4": crear_matriz(),
    "av5": crear_matriz(),
    "av6": crear_matriz()
}