# ---------
# RESERVAS 
# ---------
reservas=[]

contador_reserva = [1000]

# -----------
# ADMINISTRADORES
# -----------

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
destinos = ("BUENOS AIRES, ARGENTINA" ,"SANTA CRUZ, ARGENTINA", "MENDOZA, ARGENTINA", "MADRID,ESPAÑA","PEKIN, CHINA")


#BASE DE DATOS DE VUELOS 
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