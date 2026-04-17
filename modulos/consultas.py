from data import reservas, pasajeros, vuelos #Importa la lista global de reservas desde otro módulo

#FUNCIONES CLIENTE

def MisReservas(dni):  #Define la función que busca reservas según el DNI
    reservasUsuario = []  #Crea una lista vacía para guardar coincidencias

    for reserva in reservas:  #Recorre todas las reservas existentes
        if dni == reserva[3]:  #Compara el DNI ingresado con el campo DNI de la reserva
            reservasUsuario.append(reserva)  #Si coincide, agrega la reserva a la lista de resultados

    if len(reservasUsuario) == 0:  #Verifica si no se encontró ninguna reserva
        print("No se encontraron reservas.")  #Informa que no hay resultados
    else:  #Si sí hay reservas encontradas
         for r in reservasUsuario:
            print("\nReserva N°:", r[0])
            print("Vuelo:", r[1])
            print("Pasajero:", r[2])
            print("DNI:", r[3])
            print("Fila:", r[4], "Columna:", r[5])
            print("Día/Mes:", r[6], "/", r[7])
            print("Equipaje:", r[8])
            print("Avión:", r[9])
            print("------------------------")
        
def sumarMillas(pasajero, vuelo): #Función para sumar millas
    #Determina si el vuelo es nacional o internacional
    if vuelo[1].split(",")[1] == vuelo[2].split(",")[1]:
        millas = 100  #Nacional
    else:
        millas = 500  #Internacional

    #Suma al acumulador del pasajero
    pasajero[4] += millas

    #Muestra cuántas millas se agregaron
    print("Se sumaron", millas, "millas")
    
def verMillas(pasajero):  #Función para mostrar las millas acumuladas del pasajero
    print("Millas acumuladas:", pasajero[4]) #Imprime el total de millas

def canjear_millas(pasajero):#Función para canjear millas por descuentos
    print("\n--- CANJE DE MILLAS ---")
    print("Millas disponibles:", pasajero[4]) #Muestra millas actuales

    #Muestra opciones de canje
    print("\nOpciones:")
    print("1. $10.000 (100 millas)")
    print("2. $30.000 (250 millas)")
    print("3. $70.000 (500 millas)")

    opcion = input("Seleccione opción: ") #Pide opción al usuario

    #Asigna costo en millas y descuento según opción elegida
    if opcion == "1":
        costo = 100
        descuento = 10000
    elif opcion == "2":
        costo = 250
        descuento = 30000
    elif opcion == "3":
        costo = 500
        descuento = 70000
    else:
        print("Opción inválida") #Si la opción no es válida
        return 0

    #Verifica si el pasajero tiene suficientes millas
    if pasajero[4] < costo:
        print("No tenés suficientes millas")
        return 0

    #Descuenta las millas usadas
    pasajero[4] -= costo
    
    #Muestra resultado del canje
    print("Canje realizado. Millas restantes:", pasajero[4])

    #Devuelve el descuento para usar en la compra
    return descuento    

def verDatos(pasajero): #Función para mostrar los datos del pasajero
    print("\n--- DATOS DEL PASAJERO ---")
    print("Nombre:", pasajero[0])#Muestra nombre
    print("DNI:", pasajero[1])#Muestra DNI
    print("Email:", pasajero[2])#Muestra email
    print("Millas:", pasajero[4])#Muestra millas acumuladas
    
    
##FUNCIONES ADMINISTRADOR
    
def visualizarReservas(): # Función para visualizar las reservas
    print("Datos de las reservas: ")
    for reserva in reservas: #Bucle que recorre la lista reservas
        print("\nReserva N°:", reserva[0])
        print("Vuelo:", reserva[1])
        print("Pasajero:", reserva[2])
        print("DNI:", reserva[3])
        print("Fila:", reserva[4], "Columna:", reserva[5])
        print("Día/Mes:", reserva[6], "/", reserva[7])
        print("Equipaje:", reserva[8])
        print("Avión:", reserva[9])
        print("------------------------")

def visualizarVuelos(): # Función para visualizar los vuelos
    print("Datos de los vuelos: ")
    for vuelo in vuelos: #Bucle que recorre la lista vuelos
        print("Vuelo #", vuelo[0])
        print("Origen: ", vuelo[1])
        print("Destino:", vuelo[2])
        print("Día/Mes:", vuelo[3], "/", vuelo[4])
        print("Horario: ", vuelo[5])
        print("Avión: ", vuelo[6])


def pasajerosPorID(): # Función para visualizar pasajeros por su ID
    dni = input("Ingrese el DNI del pasajero: ")
    
    for pasajero in pasajeros: #Bucle que recorre la lista pasajeros
        if pasajero[1] == dni: #Verifica si existe algún dni en algún pasajero que coincida con el dni ingresado
            print("Pasajero: ", pasajero[0])
            print("DNI: ", pasajero[1])
            print("Email: ", pasajero[2])
            print("Pasajero: ", pasajero[4])
            return
    
    print("No se encontró un pasajero con ese DNI")#Sino imprime que no se encontró

def pasajerosPorVuelo(): # Función para visualizar pasajeros de un vuelo específico
    
    while True: #Bucle que se mantiene corriendo siempre y cuando el vuelo NO exista o el usuario decida seguir ingresado número de vuelo
        nro_vuelo = int(input("Ingrese el número de vuelo: ")) #input para ingresa número de vuelo
        
        existe = False #flag para saber si el vuelo existe
        
        for vuelo in vuelos: #Bucle que recorre lista vuelos buscando algún número de vuelo que coincida con el ingreado
            if vuelo[0] == nro_vuelo:
                existe = True #Si coincide cambia flag
                break #Corta el bucle
        
        if existe: #Si existe el vuelo
            break #corta bucle
        else: #Si no existe el vuelo
            opcion = input("Número de vuelo inválido. ¿Desea continuar? (s/n): ").lower() #Consulta si quiere continuar 
            
            while opcion != "s" and opcion != "n":
                opcion = input("Opción inválida. ¿Desea continuar? (s/n): ").lower() #Consulta nuevamente
            
            if opcion == "n":
                return
    
    encontrado = False
    
    for reserva in reservas: #Otro bucle para verificar si hay pasajeros
        if reserva[1] == nro_vuelo:
            print(f"Número de reserva: {reserva[0]}, Pasajero: {reserva[2]}, DNI: {reserva[3]}")
            encontrado = True
    
    if not encontrado: #Si no lo encuentra, indica que no hay pasajeros en ese vuelo
        print("No hay pasajeros para ese vuelo")