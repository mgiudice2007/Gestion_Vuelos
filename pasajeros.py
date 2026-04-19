#lista para guardar todos los pasajeros registrados
from data import reservas, pasajeros


def validar_datos():
    """Valida los datos ingresados por el usuario antes de registrar un pasajero."""
    # VALIDAR NOMBRE
    while True:
        nombre = input("Ingrese nombre y apellido: ")

        if nombre != "" and nombre.replace(" ", "").isalpha():
            break

        print("Error: el nombre solo debe contener letras.")

    # VALIDAR DNI
    while True:
        dni = input("Ingrese DNI: ")

        if dni.isdigit() and (len(dni) == 8 or len(dni) == 9 or len(dni) == 7):
            break

        print("Error: el DNI debe ser numérico y tener 8 o 9 dígitos.")

    # VALIDAR EMAIL
    while True:
        email = input("Ingrese email: ")

        if email != "" and "@" in email:
            break

        print("Error: email inválido.")


    # VALIDAR CONTRASEÑA
    while True:
        contraseña = input("Ingrese contraseña (mínimo 6 caracteres): ")

        if len(contraseña) >= 6:
            break

        print("Error: la contraseña debe tener al menos 6 caracteres.")
    
    #CREAR CAMPO MILLAS
    millas = 0
    
    # VERIFICAR DUPLICADO
    for pasajero in pasajeros:
        if pasajero[1] == dni:
            print("Error: ese pasajero ya está registrado.")
            return None

    return [nombre, dni, email, contraseña, millas]


def registrar_pasajero():
    """Registra un nuevo pasajero si el DNI no existe previamente."""
    print("\n--- REGISTRO DE PASAJERO ---\n")

    pasajero = validar_datos()

    if pasajero is None:
        print("No se pudo registrar el pasajero, el dni ya se encuentra registrado.")
        return

    pasajeros.append(pasajero)
    print("\nPasajero registrado correctamente.")
    input("Presione enter para continuar...")


def buscar_reserva_por_numero(numero_reserva):
    """Busca una reserva a partir de su número de reserva."""
    for reserva in reservas:
        if reserva[0] == numero_reserva:
            return reserva
    return None


def buscar_pasajero_por_dni(dni):
    """Busca un pasajero según su DNI."""
    for pasajero in pasajeros:
        if pasajero[1] == dni:
            return pasajero
    return None

def login_cliente():
    """Permite iniciar sesión al cliente y ofrece la opción de crear una cuenta."""
    while True:

        while True: 

            email = input("\nEmail: ")
            if email == "" or "@" not in email or len(email) < 6  :
                print ("El email debe contener mínimo 6 caracteres y @ obligatoriamente. ")
            else: 
                break
        
        while True:
            contraseña = input("Contraseña: ")
            if len(contraseña) < 6 :
                print ("La contraseña debe contener mínimo 6 caracteres. ")
            else:
                break


        for pasajero in pasajeros:
            if pasajero[2] == email and pasajero[3] == contraseña:
                print("\nLogin correcto.")
                return pasajero

        print("Credenciales incorrectas")

        opcion = input("\n¿No tiene cuenta? Crear cuenta (s/n): ").lower()
        
        while opcion != "s" and opcion != "n":
            print("Error, elija una opción válida")
            opcion = input("¿No tiene cuenta? Crear cuenta (s/n): ").lower()
            
        if opcion == "s":
            registrar_pasajero()
        else:
            print("Intente nuevamente")



def consulta_reserva():
    """Muestra los datos de una reserva existente a partir de su número."""
    numero_reserva = int(input("Ingrese su número de reserva: "))

    reserva = buscar_reserva_por_numero(numero_reserva)

    if reserva is None:
        print("No se encontró una reserva con ese número.")
        return

    dni_reserva = reserva[3]
    pasajero = buscar_pasajero_por_dni(dni_reserva)

    if pasajero is None:
        print("No se encontró el pasajero asociado a la reserva.")
        return

    print("\n--- INFORMACIÓN ---")
    print("Reserva Nº:", reserva[0])
    print("Vuelo:", reserva[1])
    print("Pasajero:", reserva[2])
    print("DNI:", reserva[3])
    print("Fila:", reserva[4], "Columna:", reserva[5])
    print("Día/Mes:", reserva[6], "/", reserva[7])
    print("Equipaje:", reserva[8])
    print("Avión:", reserva[9])
    print("------------------------")

