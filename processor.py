"""Procesa las consultas del Centro Horizonte mediante n8n."""

import sys
from pathlib import Path

try:
    from http_client import call_n8n, WebhookError
except ModuleNotFoundError as error:
    if error.name != "http_client":
        raise

    print("ERROR: No se encontró http_client.py.")
    print("Comprueba que esté en la misma carpeta que processor.py.")
    sys.exit(1)

from utils import (
    cargar_json,
    guardar_estado,
    validar_respuesta,
    registrar_error,
)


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
    except (OSError, ValueError) as error:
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

    except (OSError, ValueError) as error:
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

            # Enviamos la consulta y validamos la respuesta.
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
                print(f"ERROR al guardar el estado: {error_guardado}")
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
