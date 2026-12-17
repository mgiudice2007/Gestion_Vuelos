"""Registro e inicio de sesión de los pasajeros (clientes)."""
from .data import cargar, guardar, encriptar
from .validaciones import email_valido, validar_dni


def validar_datos(pasajeros):
    """Pide y valida los datos de un pasajero nuevo. Devuelve (dni, datos)."""

    # VALIDAR NOMBRE
    while True:
        nombre = input("Ingrese nombre y apellido: ").strip()
        partes = nombre.split()

        if len(partes) < 2:
            print("Error: debe ingresar nombre y apellido.")
            continue

        if not all(p.isalpha() for p in partes):
            print("Error: solo se permiten letras.")
            continue

        if any(len(p) < 2 for p in partes):
            print("Error: cada parte debe tener al menos 2 letras.")
            continue

        nombre = " ".join(p.capitalize() for p in partes)
        break

    # VALIDAR DNI
    while True:
        dni = input("Ingrese su DNI (todo junto y sin puntos): ").strip()

        if not validar_dni(dni):
            continue

        if dni in pasajeros:
            print("Error: ese DNI ya está registrado.")
            continue

        break

    # VALIDAR EMAIL
    while True:
        email = input("Ingrese email (gmail, hotmail o yahoo, terminado en .com o .com.ar): ").strip().lower()

        if not email_valido(email):
            continue

        # list comprehension para buscar emails repetidos
        if email in [p["email"] for p in pasajeros.values()]:
            print("Error: ese email ya existe.")
            continue

        break

    # VALIDAR CONTRASEÑA
    while True:
        contraseña = input("Ingrese contraseña (mínimo 6 caracteres): ")

        if len(contraseña.strip()) >= 6:
            break

        print("Error: la contraseña debe tener al menos 6 caracteres.")

    return dni, {
        "nombre": nombre,
        "email": email,
        "password": encriptar(contraseña),
        "millas": 0,
    }


def registrar_pasajero():
    """Registra un nuevo pasajero y lo guarda en pasajeros.json"""
    print("\n--- REGISTRO DE PASAJERO ---")

    pasajeros = cargar("pasajeros")
    dni, datos = validar_datos(pasajeros)
    pasajeros[dni] = datos
    guardar("pasajeros", pasajeros)

    print("Pasajero registrado correctamente. Ya puede iniciar sesión.\n")


def buscar_pasajero_por_email(email):
    """Devuelve (dni, datos) del pasajero con ese email, o None si no existe."""
    pasajeros = cargar("pasajeros")
    for dni, datos in pasajeros.items():
        if datos["email"] == email:
            return dni, datos
    return None


def login_cliente():
    """Inicio de sesión del cliente. Devuelve el DNI del pasajero, o None si decide volver."""
    print("\n--- INICIO DE SESIÓN (escriba 0 para volver) ---")

    while True:
        email = input("\nEmail: ").strip().lower()

        if email == "0":
            return None

        if not email_valido(email):
            continue

        encontrado = buscar_pasajero_por_email(email)

        if encontrado is None:
            print("Ese email no está registrado.")
            if input("¿Desea crear una cuenta? (s/n): ").strip().lower() == "s":
                registrar_pasajero()
            continue

        dni, datos = encontrado

        # Tres intentos para la contraseña
        for intento in range(3):
            contraseña = input("Contraseña: ")
            if encriptar(contraseña) == datos["password"]:
                print(f"\nLogin correcto. ¡Hola, {datos['nombre']}!")
                return dni
            print("Contraseña incorrecta.")

        print("Demasiados intentos. Vuelva a ingresar el email.")


def mostrar_reserva(nro, reserva, vuelos):
    """Muestra los datos de una reserva."""
    vuelo = vuelos.get(reserva["id_vuelo"])
    print("\nReserva N°:", nro)
    if vuelo:
        f = vuelo["fecha"]
        print(f"Vuelo {reserva['id_vuelo']}: {vuelo['origen']} → {vuelo['destino']}")
        print(f"Fecha: {f['dia']:02}/{f['mes']:02}/{f['anio']} a las {vuelo['horario']} hs")
    else:
        print("Vuelo:", reserva["id_vuelo"], "(ya no existe)")
    print("Pasajero:", reserva["nombre"], "- DNI", reserva["dni"])
    print("Asiento: fila", reserva["fila"], "- columna", reserva["columna"])
    print("Equipaje:", reserva["equipaje"])
    print(f"Total pagado: ${reserva['precio']:,} ({reserva['metodo_pago']})".replace(",", "."))
    print("------------------------")


def buscar_reserva_por_numero(dni):
    """Muestra una reserva del pasajero a partir de su número."""
    numero = input("\nIngrese el número de reserva que desea buscar: ").strip()

    reservas = cargar("reservas")
    reserva = reservas.get(numero)

    if reserva is None:
        print("No se encontró ninguna reserva con ese número.\n")
        return

    if reserva["dni"] != dni:
        print("Esa reserva no te pertenece, solo podés ver tus reservas.\n")
        return

    mostrar_reserva(numero, reserva, cargar("vuelos"))
