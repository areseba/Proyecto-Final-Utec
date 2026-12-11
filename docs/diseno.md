# Diseño de la solución

**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte  
**Tecnologías:** Python, n8n y Gemini.

## 1. Problema y alcance

El proyecto consiste en desarrollar un prototipo de gestión de consultas para el Centro Horizonte, una institución educativa ficticia que recibe preguntas relacionadas con sus cursos, inscripciones, horarios, constancias y funcionamiento institucional.

El sistema permite procesar consultas almacenadas en archivos de texto, utilizando la documentación institucional como fuente de información y un modelo de inteligencia artificial para analizar cada pregunta y determinar si puede responderse o si necesita revisión humana.

La solución está compuesta por tres elementos principales: Python, n8n y Gemini.

El alcance del prototipo comprende:

- Lectura de consultas desde archivos `.txt`.
- Carga de la documentación institucional disponible.
- Análisis y clasificación de las preguntas mediante inteligencia artificial.
- Generación de respuestas respaldadas por información documental.
- Derivación de consultas ambiguas, incompletas o que requieran intervención humana.
- Registro de resultados y conservación del estado de procesamiento mediante archivos JSON.
- Procesamiento concurrente de consultas.
- Validación de las respuestas recibidas.
- Tratamiento de errores técnicos y posibilidad de reintentar consultas fallidas.
- Registro de métricas de ejecución para evaluar el rendimiento del sistema.

## 2. Arquitectura de la solución

La solución utiliza una arquitectura en la que Python administra el procesamiento de las consultas y n8n coordina la comunicación con Gemini mediante un Webhook HTTP.

Se decidió utilizar un único Webhook y seis trabajadores simultáneos en Python. Esta configuración permite procesar varias consultas en paralelo sin necesidad de mantener diferentes endpoints de n8n.

### 2.1. Componentes principales

**Python**

Es responsable de administrar el procesamiento general del sistema:

- Leer los archivos de consultas de la carpeta `inbox/`.
- Obtener los identificadores a partir de los nombres de los archivos.
- Cargar la base de conocimiento una sola vez por ejecución.
- Consultar el archivo de estado para identificar las consultas pendientes.
- Enviar las consultas a n8n mediante solicitudes HTTP.
- Administrar seis trabajadores simultáneos.
- Recibir y validar las respuestas.
- Registrar errores técnicos.
- Guardar los resultados en `data/state.json`.
- Mostrar los resultados y las métricas en la terminal.

**n8n**

Coordina el procesamiento de cada consulta mediante un workflow compuesto por cuatro nodos:

1. **Webhook:** recibe la consulta, su identificador y la base de conocimiento.
2. **Edit Fields:** organiza los datos de entrada para preparar el mensaje que recibirá Gemini.
3. **Message a Model:** envía la pregunta y la documentación a Gemini 3.5 Flash Lite.
4. **Code (JavaScript):** interpreta la respuesta del modelo y prepara el objeto JSON que será devuelto a Python.

La base de conocimiento ya no se lee desde un nodo de archivos de n8n. Python realiza esa tarea una sola vez y envía su contenido junto con cada consulta.

**Gemini**

Es el modelo de inteligencia artificial encargado de:

- Interpretar la pregunta.
- Identificar la categoría correspondiente.
- Consultar exclusivamente la información proporcionada.
- Determinar si existe evidencia suficiente para responder.
- Generar una respuesta fundamentada o solicitar revisión humana.
- Identificar las fuentes documentales utilizadas.

Gemini no constituye una fuente de información independiente. Su función es interpretar y organizar la documentación institucional.

### 2.2. Esquema general de arquitectura

```text
                 EJECUCIÓN DE PYTHON
                         |
                         v
               Leer archivos inbox/
                         |
                         v
              Consultar data/state.json
                         |
                         v
           Cargar base de conocimiento
                  una sola vez
                         |
                         v
             Crear seis trabajadores
                         |
              +----------+----------+
              |          |          |
              v          v          v
           Consulta   Consulta   Consulta
              |          |          |
              +----------+----------+
                         |
                         v
                Un único Webhook
                         |
                         v
                    Edit Fields
                         |
                         v
                Gemini 3.5 Flash Lite
                         |
                         v
                  Code (JavaScript)
                         |
                         v
                  Respuesta JSON
                         |
                         v
               Validación en Python
                         |
                         v
               Actualizar estado JSON
                         |
                         v
              Mostrar resultados y métricas
```

## 3. Recorrido de una consulta

El procesamiento comienza cuando se ejecuta el programa Python.

1. Python recorre los archivos `.txt` de la carpeta `inbox/` y lee su contenido.
2. Obtiene el identificador de cada consulta a partir del nombre del archivo.
3. Consulta el archivo JSON de estado para determinar si la consulta ya fue procesada.
4. Si su estado es `resolved` o `needs_review`, no vuelve a enviarla.
5. Si es una consulta nueva o tiene estado `error`, la incorpora al procesamiento.
6. Python carga la base de conocimiento institucional una sola vez durante la ejecución.
7. Los seis trabajadores procesan las consultas de forma concurrente.
8. Cada trabajador envía al único Webhook de n8n el identificador, la pregunta y el contenido de la base de conocimiento.
9. n8n recibe los datos, prepara el mensaje y lo envía a Gemini.
10. Gemini analiza la consulta utilizando exclusivamente la documentación proporcionada.
11. El nodo Code interpreta la respuesta del modelo y prepara el objeto JSON.
12. n8n devuelve la respuesta a Python.
13. Python valida la estructura y el contenido de la respuesta recibida.
14. Si la respuesta es válida, actualiza el resultado de la consulta.
15. Si ocurre un error técnico, registra el identificador y el motivo correspondiente.
16. Finalmente, Python guarda los resultados en `data/state.json` y muestra un resumen de ejecución en la terminal.

### 3.1. Datos enviados al Webhook

Cada solicitud contiene los siguientes datos:

```json
{
  "id": "consulta_001",
  "question": "¿Necesito saber programación para inscribirme?",
  "knowledge_base": "Contenido de la base de conocimiento institucional..."
}
```

El identificador permite relacionar la respuesta con el archivo original. La pregunta contiene el texto de la consulta y `knowledge_base` proporciona la documentación que Gemini debe utilizar.

### 3.2. Respuesta del workflow

El workflow devuelve un objeto JSON con seis campos:

```json
{
  "id": "consulta_001",
  "category": "cursos",
  "status": "resolved",
  "answer": "No se requieren conocimientos previos de programación.",
  "reason": null,
  "sources": ["cursos"]
}
```

Python verifica que el identificador, la categoría, el estado, la respuesta, el motivo y las fuentes cumplan el contrato establecido.

## 4. Decisiones de diseño

Durante el desarrollo se tomaron decisiones para asegurar que el sistema procese las consultas de forma ordenada, genere respuestas confiables y pueda gestionar los errores.

### 4.1. Política de estados

Se decidió utilizar tres estados:

- **resolved:** indica que la consulta pudo responderse completamente utilizando información explícita de la base de conocimiento.
- **needs_review:** indica que la consulta es ambigua, falta información, está fuera del alcance o requiere intervención humana.
- **error:** indica que ocurrió un problema técnico durante el procesamiento, por ejemplo, un fallo de comunicación con n8n o una respuesta inválida.

Se eligió esta separación para distinguir los problemas relacionados con el contenido de una consulta de los problemas técnicos del sistema.

Los estados `resolved` y `needs_review` son determinados mediante el análisis realizado por Gemini y n8n, mientras que Python gestiona los errores técnicos.

### 4.2. Clasificación

Cada consulta tiene una categoría para identificar el tema al que pertenece.

Las categorías son:

- institucion
- cursos
- inscripciones
- horarios
- calendario
- certificaciones
- fuera_de_alcance

Se decidió utilizar categorías específicas porque permiten organizar las consultas y facilitar su análisis. Si una consulta no corresponde a los temas institucionales, podrá clasificarse como `fuera_de_alcance`.

### 4.3. Fundamentación de las respuestas

Se decidió que las respuestas deberán basarse exclusivamente en la información disponible en la base de conocimiento.

Cada respuesta resuelta deberá incluir las fuentes utilizadas para respaldar la información. Si no existe información suficiente para responder, el sistema deberá derivar la consulta a revisión humana.

En las consultas que contienen varias preguntas, si alguna parte no puede resolverse, se derivará la consulta completa. De esta manera se evita entregar respuestas parciales o incompletas.

### 4.4. Uso responsable de la inteligencia artificial

Se decidió utilizar la inteligencia artificial como una herramienta de apoyo para el análisis, la clasificación y la generación de respuestas a las consultas, estableciendo límites claros sobre su funcionamiento y alcance.

Gemini deberá generar respuestas basándose exclusivamente en la información disponible en la base de conocimiento, evitando inventar datos, realizar suposiciones o proporcionar información que no pueda ser respaldada por una fuente.

Para garantizar un uso responsable de la inteligencia artificial, se establecieron los siguientes criterios:

- **Confiabilidad:** las respuestas deberán estar respaldadas por información verificable de la base de conocimiento.
- **Transparencia:** se deberán identificar las fuentes utilizadas para generar cada respuesta resuelta.
- **Supervisión humana:** cuando exista información insuficiente, ambigüedad o incertidumbre, la consulta deberá derivarse a revisión humana.
- **Privacidad y seguridad:** se evitará enviar, almacenar o exponer datos personales o sensibles que no sean necesarios para el procesamiento de las consultas.
- **Imparcialidad:** se buscará generar respuestas objetivas, evitando prejuicios, discriminación y opiniones personales.
- **Limitación del alcance:** la inteligencia artificial deberá responder únicamente consultas relacionadas con los temas institucionales definidos en el proyecto.
- **Responsabilidad:** el equipo será responsable de revisar el funcionamiento del sistema, detectar posibles respuestas incorrectas y realizar las correcciones necesarias.

Se reconoce que la inteligencia artificial puede cometer errores, interpretar incorrectamente una consulta o generar información que parezca correcta sin serlo. Por este motivo, no se considerará a Gemini como una fuente de información independiente, sino como una herramienta para interpretar y organizar la información disponible.

El objetivo es aprovechar las ventajas de la inteligencia artificial sin sustituir completamente el criterio humano, promoviendo un sistema confiable, transparente, seguro y responsable.

### 4.5. Persistencia

Se decidió utilizar un archivo JSON para almacenar los resultados de las consultas, organizados mediante un identificador único.

Esta alternativa permite conservar la información entre ejecuciones y evitar que las consultas ya procesadas vuelvan a enviarse innecesariamente.

Las consultas con estado `resolved` o `needs_review` no se procesarán nuevamente. Las consultas con estado `error` podrán reintentarse en una ejecución posterior.

La escritura del estado se realiza de forma centralizada desde Python. Se utiliza un archivo temporal para preparar la actualización antes de sustituir el archivo de estado, reduciendo el riesgo de dejar información incompleta ante una interrupción.

Si el archivo JSON está corrupto, Python deberá informar el problema y evitar sobrescribirlo silenciosamente.

### 4.6. Tratamiento de errores

Los errores técnicos serán gestionados por Python y se diferenciarán de las consultas que necesitan revisión humana.

Por ejemplo, si n8n no responde o se produce un problema de comunicación, Python registrará el identificador de la consulta y el motivo del error.

Se decidió no realizar reintentos ilimitados dentro de una misma ejecución. Los errores podrán intentarse nuevamente en una ejecución posterior, conservando los resultados anteriores.

### 4.7. Procesamiento concurrente

Inicialmente se evaluaron diferentes configuraciones de trabajadores y Webhooks para determinar cuál ofrecía un equilibrio adecuado entre rendimiento y simplicidad.

Se realizaron pruebas comparativas con tres, seis, ocho y diez trabajadores, además de configuraciones con uno, dos y tres Webhooks.

A partir de los resultados se decidió utilizar seis trabajadores simultáneos y un único Webhook.

Esta configuración permite procesar varias consultas al mismo tiempo y simplifica la arquitectura, evitando la necesidad de distribuir las solicitudes entre distintos endpoints.

La gestión de las tareas concurrentes se realiza mediante `ThreadPoolExecutor` y `as_completed` en Python. El hilo principal recibe los resultados de los trabajadores, actualiza el estado y conserva la persistencia centralizada.

### 4.8. Métricas de rendimiento

Se decidió registrar métricas para evaluar el comportamiento del sistema durante las ejecuciones.

Se consideran:

- Cantidad de consultas procesadas.
- Tiempo total de ejecución.
- Tiempo acumulado de procesamiento en n8n.
- Tiempo acumulado de validación en Python.
- Tiempo promedio por consulta.

Estas métricas permiten comparar configuraciones y observar dónde se concentra el tiempo de procesamiento.

El tiempo acumulado de n8n representa la suma de las duraciones individuales de las solicitudes. Por este motivo puede ser superior al tiempo total de ejecución cuando las consultas se procesan simultáneamente.

## 5. Alternativas consideradas

| Aspecto | Decisión elegida | Alternativa considerada |
|---|---|---|
| Persistencia | Archivo JSON local para guardar los resultados de las consultas. | Base de datos externa, que requiere configuración y administración adicional. |
| Comunicación | HTTP mediante un único Webhook de n8n. | Comunicación directa entre Python y Gemini. |
| Análisis | Gemini coordinado mediante n8n. | Clasificación mediante reglas programadas en Python. |
| Lectura documental | Python carga la base de conocimiento una sola vez y la envía con cada consulta. | Leer la documentación desde un nodo de archivos de n8n en cada solicitud. |
| Concurrencia | Seis trabajadores simultáneos en Python. | Procesamiento secuencial o con diferentes cantidades de trabajadores. |
| Webhooks | Un único Webhook para todas las consultas. | Distribución entre dos o tres Webhooks. |
| Consultas parcialmente resolubles | Derivar la consulta completa a revisión humana. | Responder solamente la parte que se puede resolver. |
| Errores técnicos | Registrar el error y permitir un nuevo intento en una ejecución posterior. | Reintentar continuamente hasta obtener una respuesta. |

## 6. Organización del trabajo

El equipo está integrado por tres personas:

- Daniel Gallo.
- Sebastián Arellano.
- Pedro Leites.

### 6.1. Distribución de responsabilidades

Las responsabilidades específicas se distribuyen entre los tres integrantes de acuerdo con las tareas que requiere el proyecto, teniendo en cuenta las fortalezas, los conocimientos y las dificultades de cada uno.

La distribución es flexible y puede modificarse durante el desarrollo para favorecer la colaboración y el aprendizaje de todo el equipo.

### 6.2. Actividades del equipo

Las actividades se organizaron en las siguientes etapas:

1. **Preparación:** creación del repositorio, revisión del proyecto inicial y análisis de los requisitos.
2. **Diseño:** definición de la arquitectura, recorrido de los datos, responsabilidades y política de estados.
3. **Desarrollo:** implementación del procesamiento en Python, configuración del flujo de n8n e integración con Gemini.
4. **Pruebas:** ejecución de las consultas de ejemplo, validación de respuestas y revisión de errores.
5. **Optimización:** pruebas con diferentes cantidades de trabajadores y Webhooks, medición de tiempos y selección de la configuración final.
6. **Documentación:** actualización del diseño, registro de pruebas y elaboración de las evidencias del funcionamiento.

## 7. Revisión y colaboración

Se realizaron revisiones para comprobar:

- Que Python, n8n y Gemini se comuniquen correctamente.
- Que las respuestas respeten el formato JSON establecido.
- Que las categorías y los estados sean correctos.
- Que las respuestas estén respaldadas por fuentes de la base de conocimiento.
- Que los errores técnicos se registren correctamente.
- Que los resultados de las pruebas coincidan con lo esperado.
- Que las consultas ambiguas o con información insuficiente se deriven correctamente a revisión humana.
- Que se respete la privacidad y la seguridad de la información procesada.
- Que las respuestas sean objetivas y no contengan contenido discriminatorio.
- Que la inteligencia artificial respete los límites y las instrucciones establecidos por el equipo.
- Que la concurrencia y la persistencia funcionen correctamente.
- Que las métricas permitan evaluar el rendimiento de las diferentes configuraciones.

Los cambios importantes, las dificultades encontradas y las decisiones del equipo se registran en `docs/bitacora.md`.

La distribución de tareas puede modificarse según los avances y las necesidades que aparezcan durante el desarrollo.

## 8. Configuración final del sistema

La arquitectura implementada utiliza la siguiente configuración:

**Procesamiento Python:**
- Seis trabajadores simultáneos.
- Un único Webhook.
- Carga de la base de conocimiento una sola vez por ejecución.
- Lectura de consultas desde `inbox/`.
- Persistencia de resultados en `data/state.json`.

**Workflow n8n:**
1. Webhook.
2. Edit Fields.
3. Message a Model (Gemini 3.5 Flash Lite).
4. Code (JavaScript).

**Configuración del proyecto:**

```json
{
  "webhook_url": "http://localhost:5678/webhook/consultas-optimizadas",
  "inbox_dir": "inbox",
  "state_file": "data/state.json"
}
```

La dirección del Webhook debe coincidir con el Path configurado en n8n y el workflow debe estar publicado para utilizar el endpoint de producción.

## 9. Validación de la solución

Durante el desarrollo se realizaron pruebas funcionales, técnicas y comparativas de rendimiento.

La validación final se completó utilizando la configuración de un único Webhook y seis trabajadores simultáneos.

Se ejecutaron las doce consultas y se comprobaron las respuestas, los estados, el archivo de persistencia, la ausencia de errores técnicos, las métricas y la visualización de resultados en la terminal.

Los resultados funcionales documentados fueron:

| Estado | Cantidad |
|---|---:|
| resolved | 8 |
| needs_review | 4 |
| error | 0 |
| **Total** | **12** |

La validación permitió comprobar que el sistema puede responder preguntas respaldadas por la documentación y derivar a revisión humana aquellas que presentan ambigüedad o información insuficiente.

También se completó la recopilación de evidencias de la ejecución final.

## 10. Conclusión del diseño

La solución desarrollada permite integrar Python, n8n y Gemini para gestionar consultas institucionales mediante un flujo automatizado.

La separación de responsabilidades permite que Python controle los archivos, la concurrencia, la validación y la persistencia; n8n coordine el procesamiento; y Gemini interprete las preguntas y genere respuestas basadas exclusivamente en la documentación proporcionada.

Durante el desarrollo se evaluaron diferentes alternativas de procesamiento y se seleccionó una arquitectura simplificada de un único Webhook y seis trabajadores simultáneos.

Esta decisión permite mantener una solución más sencilla de administrar, con procesamiento concurrente y sin necesidad de distribuir las solicitudes entre múltiples endpoints.

Las pruebas funcionales y técnicas permitieron comprobar el comportamiento esperado del prototipo, incluyendo la derivación de consultas que requieren intervención humana y el tratamiento de errores técnicos.

El diseño final prioriza la confiabilidad de las respuestas, la transparencia de las fuentes, la supervisión humana, la conservación de los resultados y el uso responsable de la inteligencia artificial.

---

**Documento:** `docs/diseno.md`  
**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte.  
**Equipo:** Daniel Gallo, Sebastián Arellano y Pedro Leites.  
**Tecnologías:** Python, n8n y Gemini.  
**Estado:** diseño actualizado de acuerdo con la arquitectura implementada y validada.
