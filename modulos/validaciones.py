"""Validaciones de lo que ingresa el usuario por teclado."""
import re


def validaciones(opciones):
    """Pide una opción del menú. Devuelve el número elegido, o False si no es válida."""

    entrada = input("\nSeleccione una opción: ").strip()

    if not entrada:
        print("Debe ingresar un número.")
        return False

    try:
        entrada = int(entrada)
    except ValueError:
        print("Debe ser un número entero (sin puntos ni letras).")
        return False

    if entrada not in opciones:
        print("Opción no válida.")
        return False

    return entrada


def elegir_opcion(opciones):
    """Repite la pregunta hasta que se elija una opción válida."""
    seleccion = validaciones(opciones)
    while seleccion is False:
        seleccion = validaciones(opciones)
    return seleccion


def validar_sn(mensaje="¿Confirma? (s/n): "):
    """Pregunta por sí o no. Devuelve True si responde 's'."""
    opcion = input(mensaje).lower().strip()

    while opcion not in ["s", "n"]:
        print("Ingrese únicamente 's' o 'n'.")
        opcion = input(mensaje).lower().strip()

    return opcion == "s"


def pedir_entero(mensaje, minimo, maximo):
    """Pide un número entero entre minimo y maximo (ambos incluidos)."""
    while True:
        entrada = input(mensaje).strip()

        if not entrada.isdigit():
            print("Debe ingresar un número.")
            continue

        numero = int(entrada)
        if numero < minimo or numero > maximo:
            print(f"El número debe estar entre {minimo} y {maximo}.")
            continue

        return numero


def email_valido(email):
    """Valida el formato del email: proveedor gmail, hotmail o yahoo, terminado en .com o .com.ar"""
    if re.match(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}(\.[a-zA-Z]{2})?$", email) is None:
        print("Formato de email inválido.")
        return False

    proveedor = email.split("@")[1]

    if not (proveedor.startswith("gmail") or proveedor.startswith("hotmail") or proveedor.startswith("yahoo")):
        print("Solo se permiten emails de gmail, hotmail o yahoo.")
        return False

    if not (proveedor.endswith(".com") or proveedor.endswith(".com.ar")):
        print("El email debe terminar en .com o .com.ar")
        return False

    return True


def validar_dni(dni):
    """El DNI tiene que tener entre 7 y 9 dígitos, sin puntos."""
    if re.match(r"^\d{7,9}$", dni) is None:
        print("Error: el DNI debe tener entre 7 y 9 dígitos, sin puntos ni espacios.")
        return False
    return True
