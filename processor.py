"""Procesa las consultas del Centro Horizonte mediante un Webhook de n8n."""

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

    inicio_consulta = time.perf_counter()
    tiempo_n8n = 0.0
    tiempo_validacion = 0.0

    identificador = archivo.stem
    pregunta = ""

    try:
        pregunta = archivo.read_text(encoding="utf-8").strip()

        if not pregunta:
            raise ValueError("El archivo contiene una consulta vacía.")

        payload = {
            "id": identificador,
            "question": pregunta,
            "knowledge_base": knowledge_base,
        }

        inicio_n8n = time.perf_counter()

        try:
            respuesta = call_n8n(webhook_url, payload)
        finally:
            tiempo_n8n = time.perf_counter() - inicio_n8n

        inicio_validacion = time.perf_counter()

        try:
            validar_respuesta(respuesta, identificador)
        finally:
            tiempo_validacion = (
                time.perf_counter() - inicio_validacion
            )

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

    inicio_programa = time.perf_counter()

    tiempos_consultas = []
    tiempo_total_n8n = 0.0
    tiempo_total_validacion = 0.0

    # Contadores de consultas

    consultas_encontradas = 0
    consultas_omitidas = 0
    consultas_resueltas = 0
    consultas_derivadas = 0
    consultas_error = 0

    # Cargar configuración

    ruta_config = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path("config.json")
    )

    if not ruta_config.is_file():
        print(f"ERROR: No se encontró {ruta_config}.")
        print("Comprueba que config.json esté en la carpeta principal del proyecto.")
        return 1

    try:
        config = cargar_json(ruta_config)

    except (OSError, ValueError) as error:
        print(f"ERROR al cargar la configuración: {error}")
        return 1

    if not isinstance(config, dict):
        print("ERROR: La configuración debe ser un diccionario.")
        return 1

    campos_obligatorios = (
        "webhook_url",
        "inbox_dir",
        "state_file",
    )

    for campo in campos_obligatorios:

        if campo not in config:
            print(f"ERROR: Falta el campo {campo}.")
            return 1

        if (
            not isinstance(config[campo], str)
            or not config[campo].strip()
        ):
            print(f"ERROR: El campo {campo} no es válido.")
            return 1

    webhook_url = config["webhook_url"]
    inbox_dir = Path(config["inbox_dir"])
    state_file = Path(config["state_file"])

    # Cargar la base de conocimiento una sola vez

    knowledge_file = Path("knowledge/knowledge_base.md")

    if not knowledge_file.is_file():
        print("ERROR: No se encontró la base de conocimiento.")
        print("Comprueba que knowledge_base.md esté dentro de la carpeta knowledge.")
        return 1

    try:
        knowledge_base = knowledge_file.read_text(
            encoding="utf-8"
        ).strip()

        if not knowledge_base:
            raise ValueError(
                "La base de conocimiento está vacía."
            )

    except (OSError, UnicodeError, ValueError) as error:
        print(f"ERROR al cargar la base de conocimiento: {error}")
        return 1

    print("Base de conocimiento cargada correctamente.")

    # Cargar los estados anteriores

    try:

        if state_file.exists():

            estados = cargar_json(state_file)

            if not isinstance(estados, dict):
                raise ValueError(
                    "El archivo de estados debe contener un diccionario."
                )

        else:
            estados = {}

    except (OSError, ValueError) as error:
        print(f"ERROR al cargar los estados: {error}")
        print("El archivo de estados no será sobrescrito.")
        return 1

    # Verificar carpeta de consultas

    if not inbox_dir.is_dir():
        print(f"ERROR: No se encontró la carpeta {inbox_dir}.")
        print("Comprueba que la carpeta Inbox esté dentro del proyecto.")
        return 1

    archivos = sorted(inbox_dir.glob("*.txt"))

    consultas_encontradas = len(archivos)

    print(f"Se encontraron {consultas_encontradas} consultas.")

    if not archivos:
        print("No hay consultas para procesar.")

    # Configuración del procesamiento simultáneo

    max_workers = 6

    print(
        f"Procesando consultas con un máximo de "
        f"{max_workers} trabajadores simultáneos."
    )

    print("Envío de consultas mediante un único Webhook.")

    with ThreadPoolExecutor(
        max_workers=max_workers
    ) as executor:

        tareas = {}

        for archivo in archivos:

            identificador = archivo.stem
            estado_anterior = estados.get(identificador)

            if (
                isinstance(estado_anterior, dict)
                and estado_anterior.get("status")
                in {"resolved", "needs_review"}
            ):

                consultas_omitidas += 1

                print(
                    f"{identificador}: ya procesada. Se omite."
                )

                continue

            print(
                f"{identificador}: en cola de procesamiento..."
            )

            tarea = executor.submit(
                procesar_archivo,
                archivo,
                webhook_url,
                knowledge_base,
            )

            tareas[tarea] = identificador

        # Procesar los resultados de los trabajadores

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

                consultas_error += 1

                registrar_error(
                    estados,
                    identificador,
                    error,
                )

                try:
                    guardar_estado(state_file, estados)

                except OSError as error_guardado:
                    print(
                        f"ERROR al guardar el estado: "
                        f"{error_guardado}"
                    )
                    return 1

                print(
                    f"{identificador}: error inesperado: {error}"
                )

                consultas_completadas = (
                    consultas_resueltas
                    + consultas_derivadas
                    + consultas_error
                )

                print(
                    f"  Progreso: {consultas_completadas}/"
                    f"{len(tareas)} consultas procesadas."
                )

                continue

            tiempos_consultas.append(tiempo_consulta)

            tiempo_total_n8n += tiempo_n8n
            tiempo_total_validacion += tiempo_validacion

            if error is not None:

                consultas_error += 1

                registrar_error(
                    estados,
                    identificador,
                    error,
                )

                try:
                    guardar_estado(state_file, estados)

                except OSError as error_guardado:
                    print(
                        f"ERROR al guardar el estado: "
                        f"{error_guardado}"
                    )
                    return 1

                print(f"{identificador}: error: {error}")

            else:

                estados[identificador] = respuesta

                try:
                    guardar_estado(state_file, estados)

                except OSError as error_guardado:
                    print(
                        f"ERROR al guardar la respuesta de "
                        f"{identificador}: {error_guardado}"
                    )
                    return 1

                if respuesta["status"] == "resolved":

                    consultas_resueltas += 1

                elif respuesta["status"] == "needs_review":

                    consultas_derivadas += 1

                print(
                    f"{identificador}: {respuesta['status']}."
                )

            # Mostrar tiempos individuales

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

            # Mostrar progreso

            consultas_completadas = (
                consultas_resueltas
                + consultas_derivadas
                + consultas_error
            )

            print(
                f"  Progreso: {consultas_completadas}/"
                f"{len(tareas)} consultas procesadas."
            )

    # Calcular tiempos finales

    tiempo_ejecucion = (
        time.perf_counter() - inicio_programa
    )

    cantidad_consultas = len(tiempos_consultas)

    tiempo_promedio = (
        sum(tiempos_consultas) / cantidad_consultas
        if cantidad_consultas > 0
        else 0
    )

    # Calcular cantidad de consultas procesadas

    consultas_procesadas = (
        consultas_resueltas
        + consultas_derivadas
        + consultas_error
    )

    # Calcular porcentajes

    porcentaje_resolucion = (
        consultas_resueltas / consultas_procesadas * 100
        if consultas_procesadas > 0
        else 0
    )

    porcentaje_derivacion = (
        consultas_derivadas / consultas_procesadas * 100
        if consultas_procesadas > 0
        else 0
    )

    porcentaje_error = (
        consultas_error / consultas_procesadas * 100
        if consultas_procesadas > 0
        else 0
    )

    # Resumen de procesamiento

    print("\n" + "=" * 50)
    print("RESUMEN DE PROCESAMIENTO")
    print("=" * 50)

    print(f"Consultas encontradas: {consultas_encontradas}")
    print(f"Consultas omitidas: {consultas_omitidas}")
    print(f"Consultas procesadas: {consultas_procesadas}")

    print("-" * 50)

    print(
        f"Consultas resueltas (resolved): "
        f"{consultas_resueltas}"
    )

    print(
        f"Consultas derivadas (needs_review): "
        f"{consultas_derivadas}"
    )

    print(
        f"Consultas con errores (error): "
        f"{consultas_error}"
    )

    print("-" * 50)

    if consultas_procesadas > 0:

        print(
            f"Porcentaje de resolución: "
            f"{porcentaje_resolucion:.2f}%"
        )

        print(
            f"Porcentaje de derivación: "
            f"{porcentaje_derivacion:.2f}%"
        )

        print(
            f"Porcentaje de errores: "
            f"{porcentaje_error:.2f}%"
        )

    else:

        print(
            "No hay porcentajes: "
            "no se procesaron consultas nuevas."
        )

    print("=" * 50)

    # Resumen de rendimiento

    print("\n" + "=" * 50)
    print("RESUMEN DE RENDIMIENTO")
    print("=" * 50)

    print(f"Trabajadores simultáneos: {max_workers}")
    print("Webhooks utilizados: 1")

    print(
        f"Consultas con tiempo registrado: "
        f"{cantidad_consultas}"
    )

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

    if consultas_procesadas > 0:

        print(
            f"Proceso finalizado. Estados guardados en: "
            f"{state_file}"
        )

    else:

        print(
            "Proceso finalizado. "
            "No se modificaron los estados."
        )

    return 0
