"""Funciones auxiliares para procesar las consultas."""

import json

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
    """Registra un error para permitir un reintento."""

    estados[identificador] = {
        "status": "error",
        "reason": str(motivo),
    }


def mostrar_respuesta(pregunta, respuesta):
    """Muestra la consulta y su resultado en la terminal."""

    print("\n" + "=" * 60)

    print(f"ID: {respuesta['id']}")
    print(f"Pregunta: {pregunta}")
    print(f"Estado: {respuesta['status']}")
    print(f"Categoría: {respuesta['category']}")

    if respuesta["status"] == "resolved":
        print(f"Respuesta: {respuesta['answer']}")

    elif respuesta["status"] == "needs_review":
        print("Respuesta: Requiere revisión humana.")
        print(f"Motivo: {respuesta['reason']}")

    print("=" * 60 + "\n")

