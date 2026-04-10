#lista para guardar todos los pasajeros registrados
pasajeros = []
reservas = []
 
def validar_datos(nombre, dni, email):
   
    # validar nombre (no vacío y sin números)
    if nombre == "":
        print("Error: el nombre no puede estar vacío.")
        return False
 
    if not nombre.replace(" ", "").isalpha():
        print("Error: el nombre solo debe contener letras.")
        return False
 
    # validar DNI (solo números y longitud fija)
    if not dni.isdigit():
        print("Error: el DNI debe contener solo números.")
        return False
 
    if len(dni) != 9:
        print("Error: el DNI debe tener entre 8 y 9 dígitos.")
        return False
 
    # validar email
    if email == "" or "@" not in email:
        print("Error: el email no es válido.")
        return False
 
    # verificar que no esté repetido
    for pasajero in pasajeros:
        if pasajero[1] == dni:
            print("Error: ese pasajero ya está registrado.")
            return False
 
    return True
 
 
def registrar_pasajero():
    print("\n--- REGISTRO DE PASAJERO ---")
 
    # VALIDAR NOMBRE
    while True:
        nombre = input("Ingrese su nombre y apellido: ")
        if nombre != "" and nombre.replace(" ", "").isalpha():
            break
        print("Error: el nombre solo debe contener letras.")
 
    # VALIDAR DNI
    while True:
        dni = input("Ingrese su DNI: ")
        if dni.isdigit() and len(dni) == 9 or len(dni) == 8:
            break
        print("Error: el DNI debe tener 9 números.")
 
    # VALIDAR EMAIL
    while True:
        email = input("Ingrese su email: ")
        if email != "" and "@" in email:
            break
        print("Error: el email no es válido.")
 
    # VERIFICAR DUPLICADO
    for pasajero in pasajeros:
        if pasajero[1] == dni:
            print("Error: ese pasajero ya está registrado.")
            return
 
    pasajero = [nombre, dni, email]
    pasajeros.append(pasajero)
 
    print("Pasajero registrado correctamente.")
 
 
def buscar_reserva_por_numero(numero_reserva):
    for reserva in reservas:
        if reserva[0] == numero_reserva:
            return reserva
    return None
 
 
def buscar_pasajero_por_dni(dni):
    for pasajero in pasajeros:
        if pasajero[1] == dni:
            return pasajero
    return None
 
 
def iniciar_sesion():
    print("\n--- INICIAR SESIÓN ---")
    numero_reserva = input("Ingrese su número de reserva: ")
 
    reserva = buscar_reserva_por_numero(numero_reserva)
 
    if reserva is None:
        print("No se encontró una reserva con ese número.")
        return
 
    dni_reserva = reserva[1]
    pasajero = buscar_pasajero_por_dni(dni_reserva)
 
    if pasajero is None:
        print("La reserva existe, pero el pasajero no está registrado en el sistema.")
        return
 
    print("\n--- INFORMACIÓN DEL PASAJERO ---")
    print("Nombre y apellido:", pasajero[0])
    print("DNI:", pasajero[1])
    print("Email:", pasajero[2])
    print("Número de reserva:", reserva[0])
    print("Vuelo:", reserva[2])
 
 
def mostrar_menu():
    print("""
========================================
     SISTEMA DE RESERVAS DE VUELOS
========================================
 
Bienvenido/a.
 
Seleccione una opción para continuar:
 
1 - Registro de nuevo pasajero
2 - Consulta de reservas existentes
3 - Salir
 
""")
 
 
def main():
    opcion = ""
 
    while opcion != "3":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
 
        if opcion == "1":
            registrar_pasajero()
        elif opcion == "2":
            iniciar_sesion()
        elif opcion == "3":
            print("Gracias por usar el sistema.")
        else:
            print("Opción inválida. Intente nuevamente.")
 
 
main()