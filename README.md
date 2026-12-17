# ✈ AIR ARGES – Sistema de gestión de vuelos

Programa de consola en **Python** para administrar una aerolínea: programación de vuelos, reservas con mapa de asientos, millas y pagos. Toda la información se guarda en archivos **JSON**.

Trabajo en equipo de la materia **Programación 1** (UADE, 2026).

## Qué se puede hacer

**Cliente**
- Crear una cuenta e iniciar sesión (las contraseñas se guardan encriptadas).
- Reservar un pasaje: elegir origen, vuelo nacional o internacional, asiento en el mapa del avión y equipaje.
- Ver el **resumen de compra** con el total y pagar con **dinero en cuenta** o **QR de Mercado Pago**.
- Sumar millas con cada vuelo y **canjearlas** por descuentos.
- Cancelar reservas (el asiento se libera y se ajustan las millas).
- Consultar reservas, millas y datos personales.

**Administrador**
- Programar vuelos: el sistema valida la fecha (no domingos ni días pasados) y asigna un avión libre según el tipo de vuelo.
- Modificar la fecha o el horario de un vuelo, o eliminarlo.
- Consultas: reservas, vuelos, pasajeros por DNI, pasajeros por vuelo y cantidad de vuelos por mes.

**Tina, la asistente virtual**: entiende consultas como "quiero reservar", "cancelar" o "millas" y lleva a la opción correcta.

## Cómo ejecutarlo

Requiere Python 3.10 o superior (no usa librerías externas).

```bash
python main.py
```

### Usuarios de prueba

| Rol | Email | Contraseña |
|---|---|---|
| Administrador | lucas.fernandez@gmail.com | lucas321 |
| Cliente | juan.perez@gmail.com | juan123 |

## Estructura

```
main.py                  Programa principal
modulos/
  menu.py                Menús de bienvenida, administrador y cliente
  gestionVuelos.py       Crear, modificar, eliminar y contar vuelos
  gestionReservas.py     Crear y cancelar reservas, resumen de compra y pago
  gestionAsientos.py     Mapa de asientos de cada vuelo (matriz)
  gestionPasajeros.py    Registro e inicio de sesión de clientes
  consultas.py           Consultas y millas
  chatbot.py             Asistente virtual
  validaciones.py        Validación de lo que se ingresa por teclado
  data.py                Lectura y escritura de los archivos JSON
data/                    vuelos, reservas, pasajeros, aviones y administradores
```

## Conceptos aplicados

Funciones y modularización · listas, tuplas y diccionarios · matrices · archivos JSON · manejo de excepciones · expresiones regulares · `lambda`, `map`, `filter` y `reduce` · list comprehensions.

## Equipo

Proyecto desarrollado por Milena Giudice, Agustina Lorusso Marin, Micaela Fiore, Camila y Emanuel.

Después de la cursada, Milena terminó la migración de los datos a JSON en la parte del cliente (que había quedado a medio hacer) y sumó sus mejoras del módulo de reservas: resumen de compra con el total, métodos de pago y devolución de millas al cancelar.
