"""Bases de datos del programa"""

# ---------
# RESERVAS 
# ---------
reservas = [
    [1000, 3491, "Juan Perez", "12345678", 2, 3, 1, 1, "Sin equipaje", "av1", "1"],
    [1001, 3495, "Maria Gomez", "23456789", 5, 1, 15, 2, "Equipaje bodega", "av3", "2"],
    [1002, 3493, "Carlos Diaz", "34567890", 10, 4, 5, 1, "Equipaje de mano", "av2", "1"],
    [1003, 3503, "Ana Lopez", "45678901", 7, 2, 10, 2, "Equipaje bodega", "av4", "2"],
    [1004, 3497, "Lucia Fernandez", "56789012", 12, 6, 20, 2, "Sin equipaje", "av5", "2"],
    [1005, 3492, "Pedro Ramirez", "67890123", 3, 2, 1, 1, "Equipaje de mano", "av1", "1"],
    [1006, 3505, "Juan Perez", "12345678", 6, 4, 3, 2, "Sin equipaje", "av3", "2"],
    [1007, 3501, "Maria Gomez", "23456789", 8, 1, 25, 1, "Equipaje bodega", "av1", "1"],
    [1008, 3498, "Carlos Diaz", "34567890", 14, 5, 20, 2, "Equipaje de mano", "av5", "2"],
    [1009, 3504, "Ana Lopez", "45678901", 9, 3, 10, 2, "Sin equipaje", "av4", "2"]
]

"""Contador de reservas funciona como un contador que genera el ID de la reserva"""
contador_reserva = [1010]

# ---------------
# ADMINISTRADORES
# ---------------
administradores =  [
  ["Lucas Fernandez", "45678901", "lucas.fernandez@gmail.com", "lucas321"],
  ["Sofia Martinez", "56789012", "sofia.martinez@gmail.com", "sofia654"],
  ["Diego Alvarez", "67890123", "diego.alvarez@gmail.com", "diego987"]
]

# ------------
# PASAJEROS 
# ------------
pasajeros =  [
    ["Juan Perez", "12345678", "juan.perez@gmail.com", "juan123", 100],
    ["Maria Gomez", "23456789", "maria.gomez@gmail.com", "maria456", 300],
    ["Carlos Diaz", "34567890", "carlos.diaz@gmail.com", "carlos789", 600],
    ["Ana Lopez", "45678901", "ana.lopez@gmail.com", "ana321", 200],
    ["Lucia Fernandez", "56789012", "lucia.fernandez@gmail.com", "lucia654", 0],
    ["Pedro Ramirez", "67890123", "pedro.ramirez@gmail.com", "pedro987", 100]
]

# -----------
# DESTINOS
# -----------
destinos = ("BUENOS AIRES, ARGENTINA" ,"SANTA CRUZ, ARGENTINA", "MENDOZA, ARGENTINA", "MADRID, ESPAÑA","PEKÍN, CHINA")


#-------
#Vuelos
#-------
#Estructura => Vuelo = [nroVuelo, origen, destino, dia, mes, horario, Avion]

vuelos = [
    [3491, "BUENOS AIRES, ARGENTINA", "SANTA CRUZ, ARGENTINA", 1, 1, "8:30", "av1"],
    [3492, "SANTA CRUZ, ARGENTINA", "BUENOS AIRES, ARGENTINA", 1, 1, "20:30", "av1"],

    [3493, "BUENOS AIRES, ARGENTINA", "MENDOZA, ARGENTINA", 5, 1, "8:30", "av2"],
    [3494, "MENDOZA, ARGENTINA", "BUENOS AIRES, ARGENTINA", 5, 1, "23:30", "av2"],

    [3495, "BUENOS AIRES, ARGENTINA", "MADRID, ESPAÑA", 15, 2, "12:30", "av3"],
    [3496, "MADRID, ESPAÑA", "BUENOS AIRES, ARGENTINA", 15, 2, "20:30", "av3"],

    [3497, "BUENOS AIRES, ARGENTINA", "PEKÍN, CHINA", 20, 2, "8:30", "av5"],
    [3498, "PEKÍN, CHINA", "BUENOS AIRES, ARGENTINA", 20, 2, "16.30", "av5"],

    [3501, "BUENOS AIRES, ARGENTINA", "SANTA CRUZ, ARGENTINA", 25, 1, "12:30", "av1"],
    [3502, "SANTA CRUZ, ARGENTINA", "BUENOS AIRES, ARGENTINA", 25, 1, "16:30", "av1"],

    [3503, "MADRID, ESPAÑA", "PEKÍN, CHINA", 10, 2, "12:30", "av4"],
    [3504, "PEKÍN, CHINA", "MADRID, ESPAÑA", 10, 2, "23:30", "av4"],

    [3505, "BUENOS AIRES, ARGENTINA", "MADRID, ESPAÑA", 3, 2, "8:30", "av3"],
    [3506, "MADRID, ESPAÑA", "BUENOS AIRES, ARGENTINA", 3, 2, "16:30", "av3"]
]