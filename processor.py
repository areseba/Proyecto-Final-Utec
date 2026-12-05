import json
import sys
from pathlib import Path

from http_client import call_n8n, WebhookError

CATEGORIAS_VALIDAS = {
    "institucion",
    "cursos",
    "inscripciones",
    "horarios",
    "calendario",
    "certificaciones",
    "fuera_de_alcance",
}

FUENTES_VALIDAS = {
    "institucion",
    "cursos",
    "inscripciones",
    "calendario",
    "certificaciones",
}

CAMPOS_RESPUESTA = {
    "id",
    "category",
    "status",
    "answer",
    "reason",
    "sources",
}

def cargar_json(ruta):
    """Lee un archivo JSON y devuelve su contenido."""
    with ruta.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)
        