FILAS = 27
COLUMNAS = 7


def crear_matriz(filas, columnas):
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append({"estado": "D", "persona": None})
        matriz.append(fila)
    return matriz


def contar_libres(matriz):
    contador = 0
    for fila in matriz:
        for asiento in fila:
            if asiento["estado"] == "D":
                contador += 1
    return contador


def reservar(matriz, persona, cantidad):
    if cantidad <= 0:
        print("La cantidad debe ser mayor a 0.")
        return False
    libres = contar_libres(matriz)
    if cantidad > libres:
        print(f"No hay suficientes asientos. Libres: {libres}, pedidos: {cantidad}")
        return False
    contador = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j]["estado"] == "D" and contador < cantidad:
                matriz[i][j]["estado"] = "R"
                matriz[i][j]["persona"] = persona
                contador += 1
            if contador == cantidad:
                print(f"{persona}: {cantidad} asiento(s) reservado(s).")
                return True
    return True


def mostrar_matriz(matriz):
    print("\n" + "=" * 45)
    print(f"{'MAPA DE ASIENTOS':^45}")
    print("=" * 45)
    print(f"{'':>8}", end="")
    for j in range(len(matriz[0])):
        print(f" {j+1:>3}", end="")
    print()
    print("-" * 45)
    for i in range(len(matriz)):
        print(f"Fila {i+1:>2} |", end="")
        for j in range(len(matriz[i])):
            print(f"  {matriz[i][j]['estado']:>1} ", end="")
        print()
    libres = contar_libres(matriz)
    total = len(matriz) * len(matriz[0])
    print("-" * 45)
    print(f"Libres: {libres} | Reservados: {total - libres} | Total: {total}")
    print("=" * 45)


avion = crear_matriz(FILAS, COLUMNAS)
mostrar_matriz(avion)

reservar(avion, "García", 5)
mostrar_matriz(avion)

reservar(avion, "López", 10)
mostrar_matriz(avion)

reservar(avion, "Pérez", 3)
mostrar_matriz(avion)

reservar(avion, "Martínez", 150)
mostrar_matriz(avion)