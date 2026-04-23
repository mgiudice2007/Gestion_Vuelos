#Funciones para -Registrar datos de pasajeros  -Validar los datos  -Consultar información de pasajeros

#Lista que va a actuar como nuestra base de datos de usuarios registrados.
usuariosRegistrados=[]


#Funcion para crear el usuario de un nuevo pasajero.
# Condicion de que el dni solo puede tener una cuenta asociada 
def crearUsuario():
    pasajero= []
    nombreApellido= input("Ingrese su nombre y apellido:")
    dniPasajero= int(input("Ingrese su numero de documento sin puntos:"))
    pasajero.append(nombreApellido)
    pasajero.append(dniPasajero)
    #Recorremos sublistas de la lista para verificar que el dni ingresado no este ya :
    for i in usuariosRegistrados:
        while dniPasajero in i:
          print("El dni ingresado ya tiene una cuenta asociada, ingrese otro")
          dniPasajero= int(input("Ingrese su numero de documento sin puntos:"))
    #Guarda usuario en la lista de los usuarios registrados 
    usuariosRegistrados.append(pasajero)    
   

def  consultarDatosPasajero():
   #Pedimos al usuario que ingrese su dni.
   dniPasajero= int(input("Ingrese su numero de documento sin puntos:"))
   for i in usuariosRegistrados:
        if dniPasajero in i:
            #AGREGAR FORMA DE LA QUE SE VEN LOS DATOS DE LA LISTA.
            for p in range (len(i)):
             print("El Nombre del pasajero es:", i[p])
        else: 
            print("El dni ingresado no corresponde a ningun usuario")

 


