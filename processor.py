"""Procesa las consultas del Centro Horizonte mediante n8n."""

import json
import sys
from pathlib import Path

from http_client import call_n8n, WebhookError

try:
    from http_client import call_n8n, WebhookError
except ModuleNotFoundError as error:
    if error.name != "http_client":
        raise

    print("ERROR: No se encontró http_client.py.")
    print("Comprueba que esté en la misma carpeta que processor.py.")
    sys.exit(1)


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
 
def guardar_estado(ruta, estados):
    """Guarda los estados de forma segura mediante un archivo temporal."""

    ruta.parent.mkdir(parents=True, exist_ok=True)

    temporal = ruta.with_name(ruta.name + ".tmp")

    with temporal.open("w", encoding="utf-8") as archivo:
        json.dump(estados, archivo, ensure_ascii=False, indent=2)
        archivo.write("\n")

    temporal.replace(ruta)   


def validar_respuesta(respuesta, identificador):
    """Comprueba que la respuesta de n8n cumpla el contrato JSON."""

    if not isinstance(respuesta, dict):
        raise ValueError("La respuesta no es un objeto JSON.")

    if set(respuesta.keys()) != CAMPOS_RESPUESTA:
        raise ValueError(
            "La respuesta no contiene exactamente los seis campos requeridos."
        )

    if not isinstance(respuesta["id"], str):
        raise ValueError("El ID de la respuesta debe ser un texto.")

    if respuesta["id"] != identificador:
        raise ValueError("El ID de la respuesta no coincide con el archivo.")

    if not isinstance(respuesta["category"], str):
        raise ValueError("La categoría debe ser un texto.")

    if respuesta["category"] not in CATEGORIAS_VALIDAS:
        raise ValueError("La categoría recibida no es válida.")

    if not isinstance(respuesta["status"], str):
        raise ValueError("El estado debe ser un texto.")

    if respuesta["status"] not in {"resolved", "needs_review"}:
        raise ValueError("El estado recibido no es válido.")

    fuentes = respuesta["sources"]

    if not isinstance(fuentes, list):
        raise ValueError("El campo sources debe ser una lista.")

    if any(not isinstance(fuente, str) for fuente in fuentes):
        raise ValueError("Todas las fuentes deben ser textos.")

    if len(fuentes) != len(set(fuentes)):
        raise ValueError("El campo sources contiene fuentes duplicadas.")

    if any(fuente not in FUENTES_VALIDAS for fuente in fuentes):
        raise ValueError("La respuesta contiene una fuente no permitida.")

    if respuesta["status"] == "resolved":

        if (
            not isinstance(respuesta["answer"], str)
            or not respuesta["answer"].strip()
        ):
            raise ValueError(
                "Una respuesta resolved debe incluir answer no vacío."
            )

        if respuesta["reason"] is not None:
            raise ValueError(
                "Una respuesta resolved debe tener reason en null."
            )

        if not fuentes:
            raise ValueError(
                "Una respuesta resolved debe incluir al menos una fuente."
            )

    if respuesta["status"] == "needs_review":

        if respuesta["answer"] is not None:
            raise ValueError(
                "Una respuesta needs_review debe tener answer en null."
            )

        if (
            not isinstance(respuesta["reason"], str)
            or not respuesta["reason"].strip()
        ):
            raise ValueError(
                "Una respuesta needs_review debe incluir un motivo."
            )

    return respuesta

def registrar_error(estados, identificador, motivo):
    """Registra un error técnico o de validación para permitir un reintento."""

    estados[identificador] = {
        "status": "error",
        "reason": str(motivo),
    }  


def procesar_consultas():
    """Lee, envía, valida y guarda las consultas."""

    ruta_config = (
        Path(sys.argv[1]) if len(sys.argv) > 1 else Path("config.json")
    )

    # Comprobamos que existe el archivo de configuración.
    if not ruta_config.is_file():
        print(
            f"ERROR: No se encontró el archivo de configuración: {ruta_config}"
        )
        return 1

    # Leemos la configuración.
    try:
        configuracion = cargar_json(ruta_config)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR al leer la configuración: {error}")
        return 1

    # Comprobamos que la configuración tenga las claves necesarias.
    claves_necesarias = {
        "webhook_url",
        "inbox_dir",
        "state_file",
    }

    if (
        not isinstance(configuracion, dict)
        or not claves_necesarias.issubset(configuracion)
    ):
        print(
            "ERROR: La configuración debe incluir "
            "webhook_url, inbox_dir y state_file."
        )
        return 1

    webhook_url = configuracion["webhook_url"]
    inbox_dir_config = configuracion["inbox_dir"]
    state_file_config = configuracion["state_file"]

    if not isinstance(webhook_url, str) or not webhook_url.strip():
        print("ERROR: webhook_url debe ser un texto no vacío.")
        return 1

    if not isinstance(inbox_dir_config, str) or not inbox_dir_config.strip():
        print("ERROR: inbox_dir debe ser un texto no vacío.")
        return 1

    if not isinstance(state_file_config, str) or not state_file_config.strip():
        print("ERROR: state_file debe ser un texto no vacío.")
        return 1

    inbox_dir = Path(inbox_dir_config)
    state_file = Path(state_file_config)

    # Comprobamos que existe la base documental.
    knowledge_file = Path("knowledge/knowledge_base.md")

    if not knowledge_file.is_file():
        print(
            f"ERROR: No se encontró la base documental: {knowledge_file}"
        )
        return 1

    # Cargamos los estados anteriores.
    try:
        if state_file.exists():
            estados = cargar_json(state_file)

            if not isinstance(estados, dict):
                raise ValueError(
                    "El archivo de estados debe contener un objeto JSON."
                )
        else:
            estados = {}

    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"ERROR: No se pudo cargar el archivo de estados: {error}")
        print("El archivo original se conserva sin modificaciones.")
        return 1

    # Comprobamos que existe la carpeta de consultas.
    if not inbox_dir.is_dir():
        print(f"ERROR: No se encontró la carpeta de consultas: {inbox_dir}")
        return 1

    # Buscamos los archivos de consultas.
    archivos = sorted(inbox_dir.glob("*.txt"))

    if not archivos:
        print("No hay consultas para procesar.")
        return 0

    print(f"Se encontraron {len(archivos)} consultas.")

    # Procesamos cada consulta.
    for archivo in archivos:
        identificador = archivo.stem

        estado_anterior = estados.get(identificador)

        # No volvemos a procesar consultas ya resueltas o derivadas.
        if (
            isinstance(estado_anterior, dict)
            and estado_anterior.get("status") in {
                "resolved",
                "needs_review",
            }
        ):
            print(f"{identificador}: ya procesada. Se omite.")
            continue

        print(f"{identificador}: procesando...")

        try:
            # Leemos el contenido del archivo.
            pregunta = archivo.read_text(encoding="utf-8").strip()

            if not pregunta:
                raise ValueError(
                    "El archivo contiene una consulta vacía."
                )

            # Preparamos los datos para enviar a n8n.
            payload = {
                "id": identificador,
                "question": pregunta,
            }

            # Enviamos la consulta y validar la respuesta.
            respuesta = call_n8n(webhook_url, payload)
            validar_respuesta(respuesta, identificador)

        except (
            OSError,
            UnicodeError,
            WebhookError,
            ValueError,
            TypeError,
        ) as error:
            registrar_error(estados, identificador, error)

            try:
                guardar_estado(state_file, estados)
            except OSError as error_guardado:
                print(
                    f"ERROR al guardar el estado: {error_guardado}"
                )
                return 1

            print(f"{identificador}: error: {error}")
            continue

        # Guardamos la respuesta válida.
        estados[identificador] = respuesta

        try:
            guardar_estado(state_file, estados)
        except OSError as error_guardado:
            print(
                f"ERROR al guardar la respuesta de "
                f"{identificador}: {error_guardado}"
            )
            return 1

        print(f"{identificador}: {respuesta['status']}.")

    print(f"Proceso finalizado. Estados guardados en: {state_file}")
    return 0


if __name__ == "__main__":
    sys.exit(procesar_consultas())
