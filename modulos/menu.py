#Importaciones

from reservas import  crear_reserva, cancelar_reserva
from pasajeros import consulta_reserva
from consultas import MisReservas, verMillas, verDatos
from data import administradores

# Funciones relacionadas con el menu de los distintos usuarios del sistema.

def bienvenida():

    """Funcion de bienvenida al programa principal"""

    print("\nSISTEMA DE GESTIÓN DE AEROLÍNEA")
    print("      AIR ARGES\n")
    print("1. Iniciar sesión como Administrador")
    print("2. Iniciar sesión como Cliente")
    print("3. Crear cuenta")
    print("4. Salir\n")

    opcion = int(input("Ingrese una opción: "))

    while opcion not in [1,2,3,4]:
        print("Opción inválida. Intente nuevamente.\n")
        opcion = int(input("Ingrese una opción: "))

    return opcion

def menu_administrador():

    """ Funcion que muestra el menu de opciones del administrador"""

    print("-----MENÚ ADMINISTRADOR----\n")
    print("1. Programar vuelo")
    print("2. Modificar vuelo existente")
    print("3. Eliminar un vuelo existente")
    print("4. Vuelos por mes")
    print("5. Cerrar sesión\n")

    opcion = int(input("Ingrese una opción: "))

    while opcion not in [1,2,3,4,5]:
        print("Opción inválida. Intente nuevamente.\n")
        opcion = int(input("Ingrese una opción: "))

    return opcion

def login_administrador():
     
    """Funcion de log in para administradores"""
    while True:
        email = input("Email: ")
        contraseña = input("Contraseña: ")

        for administrador in administradores:
            if administrador[2] == email and administrador[3] == contraseña:
                print("Login correcto.")
                return administrador

        print("Credenciales incorrectas")

def administrador():
   
   """Gestiona las acciones disponibles para el administrador de la aerolínea,
     mostrando un menú de opciones y ejecutando la funcionalidad correspondiente
     según la selección del usuario."""
   
   seleccion = menu_administrador() 
   if seleccion == 1:
        crearVuelo()
   elif seleccion == 2:
        modificarVuelo()
   elif seleccion == 3:
       eliminarVuelo()
   elif seleccion == 4:
       mes = int(input("Ingrese el mes a consultar: "))
       contar_vuelos_por_mes(mes)
   elif seleccion == 5:
       print("Sesión cerrada.")

def menuCliente(): 
    
    """Función para mostrar el menú a el cliente"""
    
    print("\nMENÚ CLIENTE\n")
    print("1. Crear reserva")
    print("2. Cancelar reserva")
    print("3. Consultas")
    print("4. Cerrar sesión")
    
    opcion = input("\nSeleccione una opción: ") #Input para que el usuario seleccione una opción
    
    while opcion not in ["1", "2", "3", "4"]: #Bucle para seguir ingresando la opción por si el usuario ingresa alguna opción que no esté en el menú
        print("Opción inválida. Intente nuevamente.\n")
        opcion = input("Seleccione una opción: ")
        
    return opcion

def menuConsultas(): 
    
    """Función para mostrar el menú de consultas"""
    print("\nMENÚ CONSULTAS\n")
    print("1. Ver una reserva")
    print("2. Ver todas mis reservas")
    print("3. Ver millas")
    print("4. Ver datos personales")
    print("5. Volver al menú anterior")
    
    opcion = input("\nSeleccione una opción: ") #Input para que el usuario seleccione una opción
    
    while opcion not in ["1", "2", "3", "4", "5"]: #Bucle para ingresar nuevamente la opción si el usuario ingresa un número que no está en las opciones
        print("Opción inválida. Intente nuevamente.\n")
        opcion = input("\nSeleccione una opción: ")
        
    return opcion #Devuelve opción

def usuario(pasajero): 
    """Gestiona las acciones disponibles para el usuario registrado en la aerolínea,
     mostrando un menú de cliente y también menú de consultas, ejecutando la funcionalidad correspondiente
     según la selección del usuario."""
     
    sesion_activa = True #Sesión activa actúa como flag para saber si el usuario quiere continuar en el menu del cliente o volver al menú principal de bienvenida
    sesion_activa2 = True #Sesión activa actúa como flag para saber si el usuario quiere continuar en el menu de consultas o volver al menú de cliente 
    dni = pasajero[1] #Obtenemos dni de pasajero

    while sesion_activa == True: #Bucle para continuar en menuCliente
        seleccion = menuCliente()
        sesion_activa2 = True #Acá vuelvo a reiniciar la flag por si quiere generar una reserva y volver a menuConsultas, de lo contrario no le permitirá visualizar el menuConsultas

        if seleccion == "1":
            crear_reserva(pasajero) #llamo función para crear reserva
        if seleccion == "2":
            cancelar_reserva(pasajero) #llamo función para cancelar una reserva
        if seleccion == "3":
            while sesion_activa2 == True: #Bucle para continuar en menuConsultas
                seleccion = menuConsultas()
                
                if seleccion == "1":
                    consulta_reserva() #llamo función para consultar una reserva a partir de su ID
                if seleccion == "2":
                    MisReservas(dni) #llamo función para visualizar todas las reservas del pasajero a partir de su dni
                    input ("Presione enter para continuar... ")
                if seleccion == "3":
                    verMillas(pasajero) #llamo función para visualizar millas de un pasajero
                if seleccion == "4":
                    verDatos(pasajero) #llamo función para ver todos los datos asociados a un pasajero
                if seleccion == "5":
                    sesion_activa2 = False #cambio flag para volver al menú anterior
        if seleccion == "4":
            print("Cerrando sesión...") 
            sesion_activa = False #cambio flag para cerrar sesión
    
    return False