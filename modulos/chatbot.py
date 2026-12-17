"""Tina, la asistente virtual: reconoce palabras clave en la consulta y responde o lleva a la opción correcta."""
from .gestionPasajeros import login_cliente
from .gestionReservas import crear_reserva, cancelar_reserva
from .consultas import verMillas, OPCIONES_CANJE
from .validaciones import validar_sn

# Palabras asociadas a cada intención
intenciones = {
    "cancelar": ["cancelar", "baja", "anular", "eliminar", "devolver"],
    "reservar": ["reservar", "reserva", "comprar", "pasaje", "viajar", "vuelo"],
    "millas": ["millas", "puntos", "canje", "canjear"],
    "equipaje": ["equipaje", "valija", "maleta", "bodega", "mano"],
    "salir": ["salir", "chau", "adios", "adiós", "gracias", "nada"],
}


def interpretar_intencion(mensaje):
    """Devuelve la intención que corresponde al mensaje, o None si no se reconoce."""
    mensaje = mensaje.lower()
    # cancelar va primero: "cancelar una reserva" tiene que ser cancelar, no reservar
    for intencion in ["salir", "cancelar", "millas", "equipaje", "reservar"]:
        if any(palabra in mensaje for palabra in intenciones[intencion]):
            return intencion
    return None


def con_sesion(accion):
    """Pide iniciar sesión como cliente y, si entra, ejecuta la acción con su DNI."""
    print("Para eso tenés que iniciar sesión como cliente.")
    dni = login_cliente()
    if dni is not None:
        accion(dni)


def chatbot():
    print("\nHola, soy Tina, la asistente virtual de AIR ARGES ✈")
    print("Contame en qué te puedo ayudar (por ejemplo: 'quiero reservar', 'cancelar', 'millas', 'equipaje').")
    print("Escribí 'salir' para volver al menú.")

    while True:
        intencion = interpretar_intencion(input("\nVos: "))

        if intencion == "salir":
            print("Tina: ¡Buen viaje! Te espero cuando quieras.")
            return

        if intencion == "cancelar":
            print("Tina: ¿Querés cancelar una reserva?")
            if validar_sn():
                con_sesion(cancelar_reserva)

        elif intencion == "reservar":
            print("Tina: Los pasajes cuestan $70.000 en vuelos nacionales y $140.000 en internacionales.")
            print("¿Querés hacer una reserva ahora?")
            if validar_sn():
                con_sesion(crear_reserva)

        elif intencion == "millas":
            print("Tina: Cada vuelo nacional suma 100 millas y cada internacional, 500. Se canjean así:")
            for millas, descuento in OPCIONES_CANJE:
                print(f"   {millas} millas = ${descuento:,} de descuento".replace(",", "."))
            print("¿Querés ver cuántas millas tenés?")
            if validar_sn():
                con_sesion(verMillas)

        elif intencion == "equipaje":
            print("Tina: Podés viajar sin equipaje, con equipaje de mano ($10.000) o de bodega ($20.000).")
            print("Lo elegís al hacer la reserva.")

        else:
            print("Tina: Perdón, no te entendí. Probá con 'reservar', 'cancelar', 'millas' o 'equipaje'.")
