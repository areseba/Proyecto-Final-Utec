"""Procesa las consultas del Centro Horizonte mediante n8n."""

import sys
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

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
    mostrar_respuesta,
)



def procesar_archivo(archivo, webhook_url, knowledge_base):
    """Envía una consulta a n8n y mide sus tiempos."""

    inicio_consulta = time.perf_counter()

    tiempo_n8n = 0.0
    tiempo_validacion = 0.0

    identificador = archivo.stem
    pregunta = ""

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
            "knowledge_base": knowledge_base,
        }

        # Medimos el tiempo que demora n8n en responder.
        inicio_n8n = time.perf_counter()

        try:
            respuesta = call_n8n(webhook_url, payload)
        finally:
            tiempo_n8n = time.perf_counter() - inicio_n8n

        # Medimos el tiempo de validación de Python.
        inicio_validacion = time.perf_counter()

        try:
            validar_respuesta(respuesta, identificador)
        finally:
            tiempo_validacion = (
                time.perf_counter() - inicio_validacion
            )

        # Mostramos la consulta y su resultado.
        mostrar_respuesta(pregunta, respuesta)

        tiempo_total = time.perf_counter() - inicio_consulta

        return (
            identificador,
            respuesta,
            None,
            tiempo_total,
            tiempo_n8n,
            tiempo_validacion,
        )

    except (
        OSError,
        UnicodeError,
        WebhookError,
        ValueError,
        TypeError,
    ) as error:

        tiempo_total = time.perf_counter() - inicio_consulta

        return (
            identificador,
            None,
            error,
            tiempo_total,
            tiempo_n8n,
            tiempo_validacion,
        )


def procesar_consultas():
    """Lee, envía, valida y guarda las consultas."""

    # Iniciamos el contador general.
    inicio_programa = time.perf_counter()

    # Acumuladores de tiempos.
    tiempos_consultas = []
    tiempo_total_n8n = 0.0
    tiempo_total_validacion = 0.0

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
 
    # Cargamos la base documental una sola vez.
    try:
        knowledge_base = knowledge_file.read_text(
            encoding="utf-8"
        )

        if not knowledge_base.strip():
            raise ValueError(
                "La base de conocimiento está vacía."
            )

        print("Base de conocimiento cargada correctamente.")

    except (OSError, UnicodeError, ValueError) as error:
        print(f"ERROR al cargar la base documental: {error}")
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

    # Configuramos la concurrencia.
    max_workers = 3

    print(
        f"Procesando consultas con un máximo de "
        f"{max_workers} trabajadores simultáneos."
    )

    with ThreadPoolExecutor(max_workers=max_workers) as executor:

        tareas = {}

        # Enviamos las consultas pendientes a los trabajadores.
        for archivo in archivos:
            identificador = archivo.stem

            estado_anterior = estados.get(identificador)

            # Omitimos las consultas ya finalizadas.
            if (
                isinstance(estado_anterior, dict)
                and estado_anterior.get("status") in {
                    "resolved",
                    "needs_review",
                }
            ):
                print(f"{identificador}: ya procesada. Se omite.")
                continue

            print(f"{identificador}: enviada para procesamiento...")

            tarea = executor.submit(
                procesar_archivo,
                archivo,
                webhook_url,
                knowledge_base,
            )  

            tareas[tarea] = identificador

        # Recogemos los resultados a medida que terminan.
        for tarea in as_completed(tareas):

            identificador = tareas[tarea]

            try:
                (
                    identificador,
                    respuesta,
                    error,
                    tiempo_consulta,
                    tiempo_n8n,
                    tiempo_validacion,
                ) = tarea.result()

            except Exception as error:
                registrar_error(estados, identificador, error)

                try:
                    guardar_estado(state_file, estados)
                except OSError as error_guardado:
                    print(
                        f"ERROR al guardar el estado: {error_guardado}"
                    )
                    return 1

                print(f"{identificador}: error inesperado: {error}")
                continue

            # Acumulamos los tiempos de cada consulta.
            tiempos_consultas.append(tiempo_consulta)
            tiempo_total_n8n += tiempo_n8n
            tiempo_total_validacion += tiempo_validacion

            # Registramos los errores de las consultas.
            if error is not None:

                registrar_error(estados, identificador, error)

                try:
                    guardar_estado(state_file, estados)
                except OSError as error_guardado:
                    print(
                        f"ERROR al guardar el estado: {error_guardado}"
                    )
                    return 1

                print(f"{identificador}: error: {error}")

            else:
                # Guardamos las respuestas válidas.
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

            # Mostramos los tiempos individuales.
            print(
                f"  Tiempo total de consulta: "
                f"{tiempo_consulta:.3f} segundos"
            )

            print(
                f"  Tiempo de respuesta n8n: "
                f"{tiempo_n8n:.3f} segundos"
            )

            print(
                f"  Tiempo de validación Python: "
                f"{tiempo_validacion:.6f} segundos"
            )

    # Calculamos el tiempo total de ejecución.
    tiempo_ejecucion = time.perf_counter() - inicio_programa

    # Calculamos el promedio por consulta.
    cantidad_consultas = len(tiempos_consultas)

    tiempo_promedio = (
        sum(tiempos_consultas) / cantidad_consultas
        if cantidad_consultas > 0
        else 0
    )

    # Mostramos el resumen de rendimiento.
    print("\n" + "=" * 50)
    print("RESUMEN DE RENDIMIENTO")
    print("=" * 50)

    print(f"Consultas procesadas: {cantidad_consultas}")

    print(
        f"Tiempo total de ejecución: "
        f"{tiempo_ejecucion:.3f} segundos"
    )

    print(
        f"Tiempo acumulado de n8n: "
        f"{tiempo_total_n8n:.3f} segundos"
    )

    print(
        f"Tiempo acumulado de validación: "
        f"{tiempo_total_validacion:.6f} segundos"
    )

    print(
        f"Tiempo promedio por consulta: "
        f"{tiempo_promedio:.3f} segundos"
    )

    print("=" * 50)

    print(f"Proceso finalizado. Estados guardados en: {state_file}")

    return 0
