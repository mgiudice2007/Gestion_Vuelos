"""Menús del programa: bienvenida, administrador y cliente."""
from .consultas import (MisReservas, verMillas, verDatos, visualizarReservas, visualizarVuelos,
                        pasajerosPorID, pasajerosPorVuelo)
from .data import cargar, encriptar
from .gestionPasajeros import buscar_reserva_por_numero
from .gestionReservas import crear_reserva, cancelar_reserva
from .gestionVuelos import crearVuelo, modificarVuelo, eliminarVuelo, contar_vuelos_por_mes
from .validaciones import elegir_opcion, email_valido


def pausa():
    input("\nPresione enter para continuar...")


def bienvenida():
    """Menú de bienvenida del programa principal."""
    print("\n================================")
    print("SISTEMA DE GESTIÓN DE AEROLÍNEA")
    print("----------AIR ARGES------------")
    print("================================\n")
    print("1. Iniciar sesión como Administrador")
    print("2. Iniciar sesión como Cliente")
    print("3. Crear cuenta")
    print("4. Hablar con Tina, la asistente virtual")
    print("5. Salir")

    return elegir_opcion([1, 2, 3, 4, 5])


# ─────────────────────────────────────────────
# ADMINISTRADOR
# ─────────────────────────────────────────────

def menu_administrador():
    print("\n-----MENÚ ADMINISTRADOR----\n")
    print("1. Programar vuelo")
    print("2. Modificar fecha u horario de un vuelo")
    print("3. Eliminar un vuelo existente")
    print("4. Consultas de administrador")
    print("5. Cerrar sesión")

    return elegir_opcion([1, 2, 3, 4, 5])


def menu_Consultas_Administrador():
    print("\n--------MENÚ CONSULTAS-----------\n")
    print("1. Ver reservas existentes de clientes")
    print("2. Ver vuelos existentes")
    print("3. Buscar pasajero por DNI")
    print("4. Ver pasajeros por vuelo")
    print("5. Ver cantidad de vuelos por mes")
    print("6. Volver al menú anterior")

    return elegir_opcion([1, 2, 3, 4, 5, 6])


def login_administrador():
    """Inicio de sesión del administrador. Devuelve True si entra, False si decide volver."""
    print("\n--- ACCESO ADMINISTRADOR (escriba 0 para volver) ---")

    while True:
        email = input("\nEmail: ").strip().lower()

        if email == "0":
            return False

        if not email_valido(email):
            continue

        contraseña = input("Contraseña: ")

        for administrador in cargar("administradores").values():
            if administrador["email"] == email and administrador["password"] == encriptar(contraseña):
                print(f"\nLogin correcto. ¡Hola, {administrador['nombre']}!")
                return True

        print("Credenciales incorrectas.")


def administrador():
    """Menú del administrador: ejecuta la opción elegida hasta que cierra sesión."""
    acciones = {1: crearVuelo, 2: modificarVuelo, 3: eliminarVuelo}

    while True:
        seleccion = menu_administrador()

        if seleccion in acciones:
            acciones[seleccion]()
            pausa()

        elif seleccion == 4:
            consultas = {1: visualizarReservas, 2: visualizarVuelos, 3: pasajerosPorID,
                         4: pasajerosPorVuelo, 5: contar_vuelos_por_mes}

            seleccion = menu_Consultas_Administrador()
            while seleccion != 6:
                consultas[seleccion]()
                pausa()
                seleccion = menu_Consultas_Administrador()

        elif seleccion == 5:
            print("Sesión cerrada.\n")
            return


# ─────────────────────────────────────────────
# CLIENTE
# ─────────────────────────────────────────────

def menuCliente():
    print("\n--------MENÚ CLIENTE--------\n")
    print("1. Crear reserva")
    print("2. Cancelar reserva")
    print("3. Consultas")
    print("4. Cerrar sesión")

    return elegir_opcion([1, 2, 3, 4])


def menuConsultas():
    print("\n--------MIS CONSULTAS--------\n")
    print("1. Ver una reserva")
    print("2. Ver todas mis reservas")
    print("3. Ver millas")
    print("4. Ver datos personales")
    print("5. Volver al menú anterior")

    return elegir_opcion([1, 2, 3, 4, 5])


def usuario(dni):
    """Menú del cliente: ejecuta la opción elegida hasta que cierra sesión."""
    while True:
        seleccion = menuCliente()

        if seleccion == 1:
            crear_reserva(dni)

        elif seleccion == 2:
            cancelar_reserva(dni)

        elif seleccion == 3:
            consultas = {1: buscar_reserva_por_numero, 2: MisReservas, 3: verMillas, 4: verDatos}

            seleccion = menuConsultas()
            while seleccion != 5:
                consultas[seleccion](dni)
                pausa()
                seleccion = menuConsultas()

        elif seleccion == 4:
            print("Cerrando sesión...")
            return
