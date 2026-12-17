"""Acceso a los datos del programa: todo se guarda en archivos JSON dentro de la carpeta data."""
import hashlib
import json
import os

# Carpeta data, al lado de main.py (funciona desde cualquier carpeta en la que se ejecute el programa)
CARPETA_DATOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")

# Ciudades con las que opera la aerolínea
destinos = (
    "BUENOS AIRES, ARGENTINA",
    "SANTA CRUZ, ARGENTINA",
    "MENDOZA, ARGENTINA",
    "MADRID, ESPAÑA",
    "PEKÍN, CHINA",
    "ROMA, ITALIA",
    "LYON, FRANCIA",
    "CARACAS, VENEZUELA",
    "BOGOTA, COLOMBIA",
)


def ruta(nombre):
    """Devuelve la ruta completa del archivo JSON (por ejemplo, ruta("vuelos") -> .../data/vuelos.json)."""
    return os.path.join(CARPETA_DATOS, nombre + ".json")


def cargar(nombre):
    """Lee un archivo JSON y devuelve su contenido. Si no existe o está dañado, devuelve un diccionario vacío."""
    try:
        with open(ruta(nombre), "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print(f"Aviso: el archivo {nombre}.json está dañado. Se usa vacío.")
        return {}


def guardar(nombre, datos):
    """Guarda los datos en el archivo JSON (crea la carpeta data si no existe)."""
    os.makedirs(CARPETA_DATOS, exist_ok=True)
    with open(ruta(nombre), "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def encriptar(contraseña):
    """Las contraseñas no se guardan como texto: se guarda su hash SHA-256."""
    return hashlib.sha256(contraseña.encode("utf-8")).hexdigest()


def pais_de(ciudad):
    """'MADRID, ESPAÑA' -> 'ESPAÑA'"""
    return ciudad.split(",")[1].strip()


def es_nacional(origen, destino):
    """Un vuelo es nacional si sale y llega al mismo país."""
    return pais_de(origen) == pais_de(destino)
