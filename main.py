import sys

from modulos.chatbot import chatbot
from modulos.gestionPasajeros import login_cliente, registrar_pasajero
from modulos.menu import bienvenida, administrador, usuario, login_administrador

# Para que las tildes, la ñ y los símbolos se vean bien en cualquier consola
sys.stdout.reconfigure(encoding="utf-8")

# PROGRAMA PRINCIPAL

try:
    while True:
        seleccion = bienvenida()

        if seleccion == 1:  # Opciones de administrador
            if login_administrador():
                administrador()

        elif seleccion == 2:  # Opciones de cliente
            dni = login_cliente()
            if dni is not None:
                usuario(dni)

        elif seleccion == 3:  # Registrar un nuevo usuario
            registrar_pasajero()

        elif seleccion == 4:  # Asistente virtual
            chatbot()

        elif seleccion == 5:  # Salir
            print("¡Gracias por confiar en Aerolíneas AIR ARGES!")
            print("Saliendo...")
            break

except (KeyboardInterrupt, EOFError):
    print("\n\nPrograma cerrado. ¡Hasta pronto!")
