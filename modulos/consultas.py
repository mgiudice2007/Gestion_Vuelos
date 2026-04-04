#Función para saber la cantidad de vuelos que hay según el destino.
def VuelosPorDestino(Vuelos):
    Destino = str(input("Ingrese el destino: "))
    VuelosContador = 0
    
    #Asumimos que la matriz vuelos tiene los vuelos con los datos como: IDVuelo, Destino, Día, Horario.
    for vuelo in Vuelos:
        #Si el destino se corresponde con el destino de un vuelo.
        if Destino == vuelo[1]:
            #Subimos el contador que también funciona como flag.
            VuelosContador += 1
            print ("Vuelo: ", vuelo[0], vuelo[2], vuelo[3])
            
    #Si el contador no encuentra vuelos con ese destino.       
    if VuelosContador == 0:
        print("No se encontraron vuelos con ese destino.")
    else:
        print ("Cantidad total de vuelos: ", VuelosContador)
    
#Función para ver las reservas que tiene un pasajero.
def ReservasDelPasajero(Reservas):
    dni = int(input("Ingrese el DNI del pasajero: "))
    ReservaEncontrada = False
    
    #Asumimos que la matriz Reservas tiene las reservas ordenadas con los datos como: IDReserva, DNI, Nombre, Destino, Día, Horario. 
    for reserva in Reservas:
        #Si el DNI se corresponde con el DNI de la reserva en la matriz Reservas.
        if dni == reserva[1]:
            #printeo Destino, Día y Horario.
            print("Reserva: ", reserva[3], reserva[4], reserva[5])
            #Cambio el valor de ReservaEncontrada
            ReservaEncontrada = True
    
    #Si no encuentra ninguna reserva que se correesponda con el DNI.
    if ReservaEncontrada == False:
        print("No se encontraron reservas con ese DNI. ")

#Función para saber la cantidad de reservas que hay.
def TotalReservas(Reservas):
    print("La cantidad total de reservas es: ", len(Reservas))