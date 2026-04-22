#IMPORTACIONES
from .data import vuelos, destinos
import calendar
import random
from functools import reduce

#AVIONES DE LA AEROLINEA 
aviones = ["av1","av2","av3","av4","av5","av6"] 


#Funciones que se invocan en las funciones principales de administrador  (CREAR, MODIFICAR, ELIMINAR VUELOS)

#Implementacion de reduce
def contar_vuelos_por_mes(mes):
    vuelos_del_mes = list(filter(lambda vuelo: vuelo[4] == mes, vuelos))
    
    total = reduce(lambda acumulado, vuelo: acumulado + 1, vuelos_del_mes, 0)
    
    print(f"Vuelos programados en el mes {mes}: {total}")

def presentacion_programacion_vuelos():

    "Funcion que presenta la plataforma de programacion de vuelos"
    print("---------SISTEMA DE PROGRAMACION DE VUELOS---------------\n")
    print("El sistema te guiará automáticamente mostrando solo opciones válidas según las reglas operativas para eficiencia logistica\n")

    print("• Vuelos internacionales y Cabotaje:")
    print("Hasta dos vuelos de ida y dos de vuelta por dia en distintos horarios determinados.\n")

    print("• Domingos: no disponible programar vuelos. Aviones en MANTENIMIENTO")

def seleccion_OrigenDestino():

    """Funcion que asigna pide al administrador el origen y destino del vuelo"""
    #Usamos string formateado para codigo mas limpio.
    mensajeOrigen = (
    f"0. {destinos[0]}\n"
    f"1. {destinos[1]}\n"
    f"2. {destinos[2]}\n"
    f"3. {destinos[3]}\n"
    f"4. {destinos[4]}\n")

    mensajeDestino = (
    f"1. {destinos[1]}\n"
    f"2. {destinos[2]}\n"
    f"3. {destinos[3]}\n"
    f"3. {destinos[4]}\n")

    nroOrigen= int(input("Ingrese numero correspondiente al origen del vuelo a programar:\n" + mensajeOrigen))

    #Validamos la opcion que ingresa el administrador 
    while nroOrigen not in [0,1,2,3,4]:
        print("Opcion no valida, Ingrese nuevamente.\n")
        nroOrigen= int(input("Ingrese numero correspondiente al origen del vuelo a programar:\n" + mensajeOrigen))



    origen = destinos[nroOrigen]

    if nroOrigen == 0 :  # Buenos Aires 

        nroDestino = int(input("Ingrese numero correspondiente al destino del vuelo a programar\n" + mensajeDestino))
        while nroDestino not in [1,2,3,4]:
            print("Opcion no valida, Ingrese nuevamente.\n")
            nroDestino = int(input("Ingrese numero correspondiente al destino del vuelo a programar\n" + mensajeDestino))
        destino = destinos[nroDestino]
    
    else: # Cualquier otro orgen tendra destino en BS AS 
        destino = destinos [0]

    return(origen,destino)

def tipo_vuelo(origen,destino):

    """Funcion que asigna que tipo de vuelo es el que se esta programando en base a su orgien y destino"""

    internacionales = ["MADRID, ESPAÑA", "PEKÍN, CHINA"]
    cabotaje = ["SANTA CRUZ, ARGENTINA", "MENDOZA, ARGENTINA"]

    if destino in internacionales:
        tipoVuelo = "ida internacional"
    elif origen in internacionales:
        tipoVuelo = "vuelta internacional"
    elif destino in cabotaje:
        tipoVuelo = "ida cabotaje"
    else:
        tipoVuelo = "vuelta cabotaje"

    return tipoVuelo

def Asignacion_FechaVuelo():

    """Funcion que pide fecha en la que se quiere programar el vuelo y valida si es posible segun las condiciones planteadas"""
   
    mes=int(input("Ingrese el mes del viaje a programar:"))
    print(calendar.month(2026,mes))
    dia= int(input("Ingrese el dia del viaje a programar:"))

    # Almacena el dia de la semana como un valor - tomando el lunes como 0.
    dia_semana = calendar.weekday(2026, mes, dia)
    while dia_semana == 6:
            
            print("No se puede programar un vuelo para el dia seleccionado")
            print("El avion esta en mantenimiento los domingos.")
            print(calendar.month(2026,mes))
            dia= int(input("Ingrese el dia de su viaje:"))
            dia_semana = calendar.weekday(2026, mes, dia)

    return(mes,dia)

def seleccion_horario(tipoVuelo):
    
    """Funcion que permite al administrador asignar el horario del vuelo segun las relgas del sistema"""

    
    #VUELOS INTERNACIONALES 
    # ( SALIDAS POR LAS MAÑANAS Y VUELTAS POR LAS NOCHES PARA TENER DISPONIBILIDAD DE AVIONES )
    
    if tipoVuelo == "ida internacional":
        
        print("Horarios disponibles para progrmar vuelos de IDA INTERNACIONALES (DESDE BS AS) :")
        print("A. 8:30")
        print("B. 12:30")
        horario = input("Ingrese letra correspondiente: ")
        while horario.upper() not in ["A","B"]:
            print("Valor ingresado invalido")
            horario = input("Ingrese letra correspondiente: ")
        if horario.upper() == "A":
            return "8:30"
        else:
            return "12:30"
        
    elif tipoVuelo == "vuelta internacional":
        
        print("Horarios disponibles vuelos de VUELTA INTERNACIONALES (a BS AS):")
        print("A. 16:30")
        print("B. 20:30")
        
        horario = input("Ingrese letra correspondiente: ")
        while horario.upper() not in ["A","B"]:
            print("Valor ingresado invalido")
            horario = input("Ingrese letra correspondiente: ")
        
        if horario.upper() == "A":
            return "16:30"
        else:
            return "20:30"
      
    #VUELOS DE CABOTAJE  
    # ( UNICO AVION POR VUELO - HORARIOS FIJOS PARA EVITAR SUPERPOSICION )

    elif tipoVuelo == "ida cabotaje":
         
         print("Horarios disponibles vuelos de IDA CABOTAJE:")
         print("A. 8:30")
         print("B. 20:30")
         horario = input("Ingrese letra correspondiente: ")
         while horario.upper() not in ["A","B"]:
            print("Valor ingresado invalido")
            horario = input("Ingrese letra correspondiente: ")
        
         if horario.upper() == "A":
            return "8:30"
         else:
            return "20:30"
    
    else:
         
         print("Horarios disponibles vuelos de VUELTA CABOTAJE:")
         print("A. 12:30")
         print("B. 23:30")
         horario = input("Ingrese letra correspondiente: ")
         while horario.upper() not in ["A","B"]:
            print("Valor ingresado invalido")
            horario = input("Ingrese letra correspondiente: ")
        
         if horario.upper() == "A":
            return "12:30"
         else:
            return "23:30"
        
def aviones_por_destino(origen, destino):
    
    """Funcion que asigna los aviones posibles de uso segun su origen/destino"""

    #AVIONES TIENEN DESTINOS - ORIGENES FIJOS

    if origen == "PEKÍN, CHINA" or destino == "PEKÍN, CHINA": 
        aviones = ["av5", "av6"] # Aviones usados siempre para vuelos de/hasta China
    
    elif origen == "MADRID, ESPAÑA" or destino == "MADRID, ESPAÑA":
        aviones = ["av3", "av4"] # Aviones usados siempre para vuelos de/hasta Madrid
    
    elif origen == "MENDOZA, ARGENTINA" or destino == "MENDOZA, ARGENTINA":
        aviones = ["av2"]# Aviones usados siempre para vuelos de/hasta Mendoza
    
    elif origen == "SANTA CRUZ, ARGENTINA" or destino == "SANTA CRUZ, ARGENTINA":
        aviones = ["av1"]# Aviones usados siempre para vuelos de/hasta Santa Cruz
    
    return aviones

def asignacion_avion(origen, destino, dia, mes, horario):

    "Funcion que asigna el avion segun disponibilidad y teniendo en cuenta el destino "

   #Listas de aviones para ese destino
    aviones_posibles = aviones_por_destino(origen,destino)
    
    #Verifica cual de los aviones de la lista no esta en uso en las condiciones que puso el administrador.
    for avion in aviones_posibles:
        
        ocupado = False
        
        for vuelo in vuelos:
            if (vuelo[6] == avion and
                vuelo[2] == destino and
                vuelo[3] == dia and
                vuelo[4] == mes and
                vuelo[5] == horario):
                
                ocupado = True
                print("Avion esta en uso en las condiciones seleccionadas.")
        
        if not ocupado:
            return avion
    
    return None

def validar_nroVuelo():
    
    """Funcion para validar que numero de vuelo exista"""

    nroVuelo= input("Ingrese el numero de vuelo:")
    while not nroVuelo.isdigit():
       print("Dato ingresado no valido, debe ser un numero")
       nroVuelo= input("Ingrese el numero de vuelo:")

    nroVuelo= int(nroVuelo)

   #filtramos en los vuelos para verificar si hay un vuelo con ese nro de vuelo asociado y sino guarde none.
    vuelo= next(filter(lambda vuelo: nroVuelo in vuelo, vuelos), None)
    while vuelo ==None:
        print("Numero de vuelo no existe, intente nuevamente")
        nroVuelo= int(input("Ingrese el numero de vuelo:")) 
        vuelo= next(filter(lambda vuelo: nroVuelo in vuelo, vuelos), None)
    return(vuelo)



#Funciones para ADMINISTRADOR 

#Funcion para crear vuelos.

def crearVuelo():

    """Funcion que le permite al administrador crear vuelos y guardarlos en la base de datos (vuelos) """

    
    presentacion_programacion_vuelos()

    origen,destino= seleccion_OrigenDestino()

    tipoVuelo = tipo_vuelo(origen,destino)

    mes,dia = Asignacion_FechaVuelo()

    horario = seleccion_horario(tipoVuelo)

    avion = asignacion_avion(origen, destino, dia, mes, horario)

    if  avion == None:

        print("Vuelo no pudo ser guardado")
        print("Todos los aviones estan en uso para las condiciones ingresadas.")

    else:

        #Asignacion de nro de identificacion del vuelo.
        idVuelo= random.randint(1000, 9999)

        #Para que el ID del vuelo sea unico verificamos en la lista VUELOS que ese ID no este utilizado.

        for vuelo in vuelos:
           #Miramos si esta sino volvemos a generar otro hasta que no se repita.
           while idVuelo in vuelo:
               idVuelo= random.randint(1000, 9999)

        vuelo = [idVuelo,origen,destino,dia,mes,horario,avion]

        vuelos.append(vuelo)
        
        # MOSTRAR RESUMEN

        print("\n--- RESUMEN ---\n")
        print("NUMERO DE VUELO:", idVuelo)
        print("ORIGEN:", origen)
        print("DESTINO:", destino )
        print("FECHA:", dia,"/", mes,"/",2026)
        print("HORARIO", horario)
        print("AVION ASIGNADO:", avion)

        print("El vuelo se guardo exitosamente!")


#Funcion para modificar un vuelo 

def modificarVuelo():

    """Funcion que permite al administrador modificar Fecha/Hora de un vuelo """

    vuelo= validar_nroVuelo()
    idVuelo= vuelo[0]
    origen= vuelo[1]
    destino= vuelo[2]


    datoAmodificar= int(input("Ingrese el numero correspondiente al dato a modificar:\n"
                        f"1. Fecha\n"
                        f"2. Hora\n"))
    
    while datoAmodificar not in [1,2]:
            
            print("Dato no valido Ingrese nuevamente")

            datoAmodificar= int(input("Ingrese el numero correspondiente al dato a modificar:\n"
            f"1. Fecha\n"
            f"2. Hora\n"))

    if datoAmodificar==1:
        #Invocamos funcion para pedir nueva fecha en que se quiere generar el vuelo.
        mes,dia=Asignacion_FechaVuelo()  

        vuelo[-3]= mes
        vuelo[-4] = dia

        print("\n--- RESUMEN DE VUELO MODIFICADO ---\n")
        print("NUMERO DE VUELO:", idVuelo)
        print("ORIGEN:", origen)
        print("DESTINO:", destino )
        print("FECHA:", dia,"/", mes,"/",2026)
        

        print("Dia del vuelo se ha modificado con exito")

    else: #CASO DE QUERER MODIFICAR EL HORARIO
        tipoVuelo= tipo_vuelo(origen,vuelo)
        horario=seleccion_horario(tipoVuelo)
        dia= vuelo[-4]
        mes=vuelo[-3]
        #VALIDAR EL AVION QUE ESTE DISPONIBLE A ESE HORARIO 
        avion = asignacion_avion(origen, destino, dia, mes, horario)

        if  avion == None:
            print("Vuelo no pudo ser modificado")
            print("Todos los aviones estan en uso para las condiciones ingresadas.")
        else:
            vuelo[5]= horario
            vuelo[6]= avion

            print("\n--- RESUMEN DE VUELO MODIFICADO ---\n")
            print("NUMERO DE VUELO:", idVuelo)
            print("ORIGEN:", origen)
            print("DESTINO:", destino )
            print("FECHA:", dia,"/", mes,"/",2026)
            print("HORARIO", horario)
           

            print("Horario del vuelo se modifico con exito")

#Funcion para eliminar un vuelo

def eliminarVuelo():
    
    vuelo= validar_nroVuelo()
    nroVuelo= vuelo [0]
    
    for i in range(len(vuelos)):
        if vuelos == nroVuelo:
            vuelos.pop(i)
            print("Vuelo eliminado")
            return
    
    print("No se encontró el vuelo")      
            
   
            



       







