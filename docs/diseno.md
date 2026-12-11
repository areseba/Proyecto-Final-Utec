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
- Visualización de los resultados individuales y de un resumen general del procesamiento en la terminal.

## 2. Arquitectura de la solución

La solución utiliza una arquitectura en la que Python administra el procesamiento de las consultas y n8n coordina la comunicación con Gemini mediante un Webhook HTTP.

Se decidió utilizar un único Webhook y seis trabajadores simultáneos en Python. Esta configuración permite procesar varias consultas en paralelo sin necesidad de mantener diferentes endpoints de n8n.

Durante las últimas pruebas se evaluaron dos versiones del workflow: una de cuatro etapas y otra de seis etapas. La versión de cuatro etapas se mantiene como candidata para la configuración definitiva por su menor complejidad y por los resultados observados, aunque la comparación debe repetirse utilizando exactamente el mismo conjunto de consultas.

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
- Mostrar los resultados individuales de las consultas.
- Presentar un resumen con las cantidades de consultas procesadas, resueltas, derivadas a revisión humana y con errores.
- Registrar métricas de ejecución y rendimiento.

**n8n**

Coordina el procesamiento de cada consulta mediante un workflow.

La versión de cuatro etapas está compuesta por:

1. **Webhook:** recibe la consulta, su identificador y la base de conocimiento.
2. **Edit Fields:** organiza los datos de entrada para preparar el mensaje que recibirá Gemini.
3. **Message a Model:** envía la pregunta y la documentación a Gemini 3.5 Flash Lite.
4. **Code (JavaScript):** interpreta la respuesta del modelo y prepara el objeto JSON que será devuelto a Python.

También se implementó y probó una versión alternativa de seis etapas para comparar el funcionamiento y el rendimiento de ambas configuraciones.

La base de conocimiento no se lee desde un nodo de archivos de n8n. Python realiza esa tarea una sola vez y envía su contenido junto con cada consulta.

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
            Mostrar resultados individuales
                         |
                         v
              Mostrar resumen y métricas
```

### 2.3. Versiones del workflow evaluadas

Durante las pruebas se trabajó con dos configuraciones:

| Configuración | Etapas | Finalidad |
|---|---:|---|
| Workflow de cuatro etapas | 4 | Configuración simplificada para procesar las consultas. |
| Workflow de seis etapas | 6 | Configuración alternativa para comparar el procesamiento y el comportamiento. |

Ambas versiones utilizan la integración con Python, un único Webhook y seis trabajadores simultáneos.

La versión de cuatro etapas es la candidata para continuar con la implementación final. La selección se basa en la menor complejidad del flujo y en los resultados obtenidos durante las pruebas, sin considerar definitiva la comparación hasta repetirla con entradas idénticas.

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
16. El hilo principal recibe los resultados de los trabajadores y centraliza las actualizaciones del estado.
17. Finalmente, Python guarda los resultados en `data/state.json` y muestra los resultados y las métricas de ejecución en la terminal.
15. Si ocurre un error técnico, registra el identificador de la consulta y el motivo correspondiente.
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

### 3.3. Presentación de resultados en la terminal

Se mejoró la visualización de los resultados para facilitar el seguimiento de cada consulta y la interpretación de las ejecuciones.

El sistema muestra información individual de cada consulta, incluyendo:

- Identificador.
- Pregunta.
- Estado obtenido.
- Categoría.
- Respuesta, cuando fue resuelta.
- Motivo de revisión o error, cuando corresponde.

Al finalizar el procesamiento, presenta un resumen general con:

- Consultas encontradas.
- Consultas omitidas.
- Consultas procesadas.
- Consultas resueltas (`resolved`).
- Consultas derivadas a revisión humana (`needs_review`).
- Consultas con errores (`error`).
- Porcentajes de resolución, derivación y error.
- Cantidad de trabajadores simultáneos.
- Cantidad de Webhooks utilizados.
- Tiempo total de ejecución.
- Tiempo acumulado de procesamiento en n8n.
- Tiempo acumulado de validación en Python.
- Tiempo promedio por consulta.

Esta presentación permite conocer rápidamente el resultado de cada ejecución y facilita la comparación entre diferentes configuraciones.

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

### 4.4. Criterios generales de uso responsable de la inteligencia artificial

Se decidió utilizar la inteligencia artificial como una herramienta de apoyo para el análisis, la clasificación y la generación de respuestas a las consultas, estableciendo límites claros sobre su funcionamiento y alcance.

Gemini deberá generar respuestas basándose exclusivamente en la información disponible en la base de conocimiento, evitando inventar datos, realizar suposiciones o proporcionar información que no pueda ser respaldada por una fuente.

Para garantizar un uso responsable de la inteligencia artificial, se establecieron los siguientes criterios:

- **Confiabilidad:** las respuestas deberán estar respaldadas por información verificable de la base de conocimiento.
- **Transparencia:** se deberán identificar las fuentes utilizadas para generar cada respuesta resuelta.
- **Supervisión humana:** cuando exista información insuficiente, ambigüedad o incertidumbre, la consulta deberá derivarse a revisión humana.
- **Privacidad y seguridad:** se evitará enviar, almacenar o exponer datos personales o sensibles que no sean necesarios para el procesamiento.
- **Imparcialidad:** se buscará generar respuestas objetivas, evitando prejuicios, discriminación y opiniones personales.
- **Limitación del alcance:** la inteligencia artificial deberá responder únicamente consultas relacionadas con los temas institucionales definidos en el proyecto.
- **Responsabilidad:** el equipo será responsable de revisar el funcionamiento del sistema, detectar posibles respuestas incorrectas y realizar las correcciones necesarias.

Se reconoce que la inteligencia artificial puede cometer errores, interpretar incorrectamente una consulta o generar información que parezca correcta sin estar respaldada. Por este motivo, no se considerará a Gemini como una fuente de información independiente, sino como una herramienta para interpretar y organizar la información disponible.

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

En las pruebas recientes se detectó un error HTTP 500 en una consulta procesada mediante el workflow de seis etapas. Este caso permitió comprobar la importancia de registrar los errores y mantener la posibilidad de volver a procesar las consultas fallidas.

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
- Cantidad de consultas resueltas.
- Cantidad de consultas derivadas a revisión humana.
- Cantidad de consultas con errores.
- Porcentajes de resolución, derivación y error.
- Tiempo total de ejecución.
- Tiempo acumulado de procesamiento en n8n.
- Tiempo acumulado de validación en Python.
- Tiempo promedio por consulta.

Estas métricas permiten comparar configuraciones y observar dónde se concentra el tiempo de procesamiento.

El tiempo acumulado de n8n representa la suma de las duraciones individuales de las solicitudes. Por este motivo puede ser superior al tiempo total de ejecución cuando las consultas se procesan simultáneamente.

### 4.9. Criterios del prompt y control de respuestas

Se actualizaron los criterios del prompt utilizado por Gemini para reforzar la fundamentación de las respuestas y reducir las clasificaciones incorrectas.

Entre los criterios establecidos se encuentran:

- Utilizar exclusivamente la base de conocimiento proporcionada.
- No inventar datos ni completar información faltante mediante suposiciones.
- No interpretar la ausencia de información como una respuesta negativa.
- No confirmar actividades, modalidades o fechas futuras sin evidencia explícita.
- Derivar a revisión humana las consultas ambiguas o incompletas.
- Derivar la consulta completa cuando alguna de sus partes no pueda responderse.
- Mantener el contrato JSON establecido.
- Identificar correctamente las categorías y las fuentes documentales.

Durante las pruebas se detectó que una consulta sobre cursos presenciales futuros fue respondida como `resolved`, a pesar de que la documentación no permitía confirmar si esos cursos se ofrecerían.

Por este motivo se reforzó el criterio de que la falta de información confirmada debe producir `needs_review`, y no una respuesta negativa.

## 5. Alternativas consideradas

| Aspecto | Decisión elegida | Alternativa considerada |
|---|---|---|
| Persistencia | Archivo JSON local para guardar los resultados de las consultas. | Base de datos externa, que requiere configuración y administración adicional. |
| Comunicación | HTTP mediante un único Webhook de n8n. | Comunicación directa entre Python y Gemini. |
| Análisis | Gemini coordinado mediante n8n. | Clasificación mediante reglas programadas en Python. |
| Lectura documental | Python carga la base de conocimiento una sola vez y la envía con cada consulta. | Leer la documentación desde un nodo de archivos de n8n en cada solicitud. |
| Concurrencia | Seis trabajadores simultáneos en Python. | Procesamiento secuencial o con diferentes cantidades de trabajadores. |
| Webhooks | Un único Webhook para todas las consultas. | Distribución entre dos o tres Webhooks. |
| Workflow | Cuatro etapas como configuración candidata. | Workflow alternativo de seis etapas. |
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
5. **Optimización:** pruebas con diferentes cantidades de trabajadores y Webhooks, medición de tiempos y selección de la configuración candidata.
6. **Documentación:** actualización del diseño, registro de pruebas y elaboración de las evidencias del funcionamiento.
7. **Preparación de la defensa:** elaboración de la presentación del proyecto y organización de los resultados, decisiones técnicas y evidencias para explicar el funcionamiento de la solución.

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
- Que las versiones alternativas del workflow se comparen utilizando las mismas consultas.

Los cambios importantes, las dificultades encontradas y las decisiones del equipo se registran en `docs/bitacora.md`.

La distribución de tareas puede modificarse según los avances y las necesidades que aparezcan durante el desarrollo.

## 8. Configuración del sistema

La configuración utilizada en las pruebas recientes es la siguiente:

**Procesamiento Python:**

- Seis trabajadores simultáneos.
- Un único Webhook.
- Carga de la base de conocimiento una sola vez por ejecución.
- Lectura de consultas desde `inbox/`.
- Persistencia de resultados en `data/state.json`.
- Presentación de resultados individuales y resumen general en la terminal.

**Workflow candidato de n8n:**

**Workflow n8n:**

1. Webhook.
2. Edit Fields.
3. Message a Model (Gemini 3.5 Flash Lite).
4. Code (JavaScript).

También se conserva la versión alternativa de seis etapas para las pruebas comparativas.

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

Inicialmente se ejecutaron doce consultas, con los siguientes resultados:

| Estado | Cantidad |
|---|---:|
| resolved | 8 |
| needs_review | 4 |
| error | 0 |
| **Total** | **12** |

Posteriormente, el 11/12/2026, se realizaron pruebas con quince consultas utilizando las versiones de cuatro y seis etapas del workflow.

### 9.1. Resultados del workflow de cuatro etapas

| Estado | Cantidad |
|---|---:|
| resolved | 10 |
| needs_review | 5 |
| error | 0 |
| **Total** | **15** |

**Métricas de ejecución:**

- Tiempo total: 22,522 segundos.
- Tiempo acumulado n8n: 69,031 segundos.
- Tiempo acumulado de validación Python: 0,000189 segundos.
- Tiempo promedio por consulta: 4,603 segundos.

### 9.2. Resultados del workflow de seis etapas

| Estado | Cantidad |
|---|---:|
| resolved | 10 |
| needs_review | 4 |
| error | 1 |
| **Total** | **15** |

**Métricas de ejecución:**

- Tiempo total: 22,913 segundos.
- Tiempo acumulado n8n: 69,502 segundos.
- Tiempo acumulado de validación Python: 0,000195 segundos.
- Tiempo promedio por consulta: 4,634 segundos.

### 9.3. Análisis de los resultados

Ambas versiones procesaron quince consultas y obtuvieron diez respuestas con estado `resolved`.

El workflow de cuatro etapas finalizó 0,391 segundos antes y no registró errores técnicos en esa ejecución. La versión de seis etapas registró un error HTTP 500 en `consulta_015`.

Sin embargo, las ejecuciones no utilizaron exactamente los mismos archivos de entrada: la versión de cuatro etapas incluyó `consulta_017`, mientras que la de seis etapas incluyó `consulta_015`.

Por lo tanto, los resultados sirven como una comparación inicial, pero no permiten afirmar que una versión sea definitivamente superior.

También se identificó que `consulta_011` requiere revisión, porque la falta de información confirmada sobre cursos presenciales futuros no permite generar una respuesta negativa. En la prueba de seis etapas se detectó además una clasificación de categoría que requiere revisión en `consulta_013`.

### 9.4. Estado de la validación

La arquitectura de un único Webhook y seis trabajadores simultáneos fue ejecutada en las pruebas recientes.

Se comprobó la carga de la base de conocimiento, la comunicación con n8n y Gemini, el procesamiento concurrente, la validación de las respuestas, la persistencia en JSON y la presentación de los resultados en la terminal.

La versión de cuatro etapas se mantiene como candidata para la configuración final.

Para cerrar la comparación se requiere repetir las dos ejecuciones con los mismos quince archivos y revisar los casos funcionales detectados.

## 10. Uso responsable de IA

El proyecto incorpora inteligencia artificial para analizar, clasificar y responder consultas institucionales del Centro Horizonte. Debido a que las respuestas pueden influir en la información que reciben las personas interesadas en la institución, se considera necesario identificar los riesgos, las limitaciones y las responsabilidades asociadas al uso de esta tecnología.

El objetivo es utilizar la inteligencia artificial como una herramienta de apoyo, manteniendo criterios de equidad, justicia, transparencia, privacidad y supervisión humana.

### 10.1. Datos y documentación utilizada

El sistema utiliza como fuente de información la documentación institucional almacenada en la base de conocimiento `knowledge/knowledge_base.md` y las consultas escritas en archivos de texto de la carpeta `inbox/`.

La documentación se proporciona a Gemini como contexto para interpretar las preguntas y generar respuestas. **No se utiliza para entrenar ni modificar el modelo.**

La calidad de las respuestas depende directamente de la información disponible. Si la documentación está incompleta, desactualizada o contiene contradicciones, el sistema puede generar respuestas insuficientes o derivar consultas que podrían resolverse con información más precisa.

También pueden existir diferencias en la interpretación de preguntas según su redacción. Por ejemplo, una pregunta incompleta, con errores ortográficos o que utilice expresiones diferentes a las de la documentación puede dificultar la identificación de la información correspondiente.

**Medidas implementadas:**

- Se estableció que Gemini debe utilizar exclusivamente la base de conocimiento proporcionada.
- Se definió que las consultas sin información suficiente deben pasar a `needs_review`.
- Se establecieron categorías y fuentes documentales para organizar y respaldar las respuestas.
- Se decidió derivar la consulta completa a revisión humana cuando alguna de sus partes no pueda resolverse.

**Mejoras pendientes:**

- Establecer un procedimiento periódico de revisión y actualización de la documentación.
- Incorporar pruebas con preguntas equivalentes redactadas de distintas maneras.
- Evaluar el comportamiento ante errores ortográficos, expresiones coloquiales y preguntas incompletas.
- Detectar y corregir contradicciones o información duplicada en la base documental.

### 10.2. Herramientas, procesos y transparencia

Para desarrollar la solución se utilizaron Python, n8n y Gemini 3.5 Flash Lite.

Python administra los archivos, la concurrencia, la validación de las respuestas y la persistencia de los resultados. n8n coordina el flujo de procesamiento mediante un Webhook y los nodos correspondientes. Gemini interpreta las consultas utilizando la documentación institucional.

Durante el desarrollo se evaluaron distintas configuraciones de trabajadores y Webhooks. Finalmente, se eligió un único Webhook y seis trabajadores simultáneos, priorizando un equilibrio entre rendimiento y simplicidad.

La utilización de inteligencia artificial implica que una respuesta puede parecer correcta sin estar completamente respaldada por la documentación. Por este motivo, se establecieron instrucciones para limitar las respuestas a la información disponible y se implementaron validaciones en Python.

**Medidas implementadas:**

- Uso de una base de conocimiento como fuente de información.
- Identificación de las fuentes documentales utilizadas en las respuestas resueltas.
- Validación de los seis campos del objeto JSON: `id`, `category`, `status`, `answer`, `reason` y `sources`.
- Comprobación de la coherencia entre los estados y el contenido de las respuestas.
- Registro de errores técnicos y conservación de los resultados.
- Pruebas funcionales y técnicas con doce consultas.

La validación final permitió obtener ocho consultas `resolved`, cuatro `needs_review` y ningún error técnico. Estos resultados demuestran el funcionamiento esperado en el conjunto de pruebas utilizado, pero no garantizan que el sistema responda correctamente ante cualquier consulta futura.

**Mejoras pendientes:**

- Ampliar el conjunto de pruebas con preguntas más variadas y casos límite.
- Evaluar periódicamente la precisión de las respuestas y la clasificación.
- Incorporar una revisión humana sistemática de las respuestas antes de utilizarlas en un entorno real.
- Mantener un registro de los cambios realizados en las instrucciones y en la base de conocimiento.

Las decisiones y pruebas realizadas durante el desarrollo se encuentran documentadas en `docs/bitacora.md` y `docs/pruebas.md`.

### 10.3. Equidad, justicia y posibles sesgos

El sistema debe ofrecer un tratamiento coherente a consultas que solicitan información equivalente, independientemente de la forma en que estén redactadas.

Un posible riesgo es que Gemini interprete de manera diferente preguntas similares debido a diferencias en el vocabulario, la extensión, los errores de escritura o la forma de expresarse de cada persona.

Esto podría provocar que algunas consultas reciban respuestas y otras sean derivadas a revisión humana, aunque ambas busquen obtener la misma información.

También existe el riesgo de que la documentación disponible represente de manera incompleta determinados temas, lo que podría generar respuestas desiguales para personas que consultan sobre diferentes aspectos de la institución.

**Medidas implementadas:**

- Se definió una misma base documental para todas las consultas.
- Se establecieron categorías y criterios de respuesta comunes.
- Se estableció la derivación a revisión humana cuando no existe información suficiente.
- Se limitó la generación de respuestas a información respaldada por la documentación.

**Mejoras pendientes:**

- Comparar cómo responde el sistema ante preguntas equivalentes con diferentes redacciones.
- Incorporar casos de prueba que permitan detectar diferencias injustificadas en la clasificación.
- Revisar que la documentación cubra de manera equilibrada los distintos temas institucionales.
- Evaluar periódicamente posibles respuestas discriminatorias o interpretaciones sesgadas.

La revisión de estos aspectos permitirá mejorar la consistencia del sistema y reducir el riesgo de ofrecer un tratamiento desigual a las personas usuarias.

### 10.4. Seguridad y privacidad

En la arquitectura implementada, Python envía a n8n el identificador de la consulta, su pregunta y el contenido de la base de conocimiento. n8n transmite esos datos a Gemini para realizar el análisis.

Los resultados se almacenan localmente en `data/state.json`, mientras que los archivos originales permanecen en `inbox/`.

Por lo tanto, la información incluida en las consultas y en la documentación puede salir del entorno local al utilizar el servicio externo de inteligencia artificial.

En un entorno real, las consultas podrían contener nombres, teléfonos, direcciones, datos académicos u otra información personal. Su envío sin controles adecuados podría generar riesgos para la privacidad de estudiantes, familias y personal de la institución.

**Medidas implementadas:**

- Se utiliza un prototipo de una institución educativa ficticia.
- Los resultados del procesamiento se guardan localmente mediante archivos JSON.
- Se utiliza documentación institucional como contexto para procesar las consultas.

**Mejoras pendientes:**

- Anonimizar o eliminar datos personales antes de enviar consultas a Gemini.
- Proteger las claves API y credenciales mediante variables de entorno o mecanismos seguros de almacenamiento.
- Evitar incluir credenciales, tokens o información sensible en el repositorio y en las capturas de pantalla.
- Revisar los archivos y evidencias antes de compartirlos o realizar la entrega.
- Definir políticas de acceso, conservación y eliminación de datos.
- Revisar las condiciones de privacidad y tratamiento de datos del proveedor de inteligencia artificial antes de utilizar información real.

El prototipo no debe utilizarse para procesar consultas con datos personales reales sin implementar previamente estas medidas y verificar las condiciones de seguridad correspondientes.

### 10.5. Funcionalidades, alcance y supervisión humana

El sistema está diseñado para procesar consultas relacionadas con la información institucional disponible: institución, cursos, inscripciones, horarios, calendario y certificaciones.

No está diseñado para tomar decisiones administrativas, resolver situaciones particulares que requieran evaluar documentación personal ni sustituir la atención humana.

Se establecieron tres estados para comunicar el resultado del procesamiento:

- `resolved`: la consulta pudo responderse con información disponible en la base de conocimiento.
- `needs_review`: la consulta presenta ambigüedad, información insuficiente, está fuera del alcance o necesita intervención humana.
- `error`: ocurrió un problema técnico durante el procesamiento.

Esta distinción permite evitar que una consulta sin respuesta documental sea tratada como un error técnico o que el sistema presente una respuesta no fundamentada como si fuera válida.

Cuando una consulta queda en `needs_review`, el sistema registra el motivo y no genera una respuesta definitiva. La intervención de una persona es necesaria para analizar el caso y proporcionar la información correspondiente.

**Medidas implementadas:**

- Definición de los estados `resolved`, `needs_review` y `error`.
- Validación de la coherencia entre el estado, la respuesta y el motivo.
- Derivación de consultas ambiguas o insuficientemente documentadas.
- Exclusión de consultas fuera del alcance institucional.
- Conservación del estado para evitar procesamientos innecesarios.

**Mejoras pendientes:**

- Definir un procedimiento operativo para que una persona responsable atienda las consultas derivadas.
- Incorporar un mecanismo para registrar la resolución humana de cada consulta.
- Comunicar claramente a las personas usuarias que las respuestas automáticas pueden requerir verificación.
- Establecer un canal de contacto con la institución para consultas que no puedan resolverse automáticamente.

### 10.6. Riesgos, consecuencias y acciones de mejora

| Riesgo o limitación | Posible consecuencia | Medida para reducirlo |
|---|---|---|
| Documentación incompleta o desactualizada | Respuestas incorrectas o derivaciones innecesarias. | Revisar y actualizar la base de conocimiento. |
| Preguntas ambiguas o con errores de escritura | Interpretaciones incorrectas o clasificación inadecuada. | Ampliar las pruebas con distintas formas de redacción. |
| Respuestas no respaldadas por la documentación | Desinformación para las personas usuarias. | Mantener restricciones, validar fuentes y realizar revisión humana. |
| Diferencias de interpretación entre consultas equivalentes | Tratamiento desigual de las personas. | Comparar resultados con preguntas equivalentes. |
| Datos personales enviados al proveedor externo | Exposición de información sensible. | Anonimizar los datos y establecer controles de privacidad. |
| Falta de seguimiento de consultas derivadas | Consultas sin resolver para las personas usuarias. | Implementar un procedimiento de revisión y seguimiento humano. |

Las medidas implementadas permiten reducir algunos de estos riesgos en el prototipo, pero no eliminan completamente las limitaciones propias de los modelos de inteligencia artificial ni sustituyen los controles necesarios para un uso institucional real.

### 10.7. Comunicación de las limitaciones a las personas usuarias

Si la solución se implementara en un entorno real, sería necesario informar que las respuestas son generadas automáticamente a partir de la documentación institucional disponible y que pueden requerir confirmación.

También se debería explicar que:

- El sistema no dispone de información que no esté incluida en su base de conocimiento.
- Algunas consultas pueden necesitar revisión por parte de una persona.
- Las respuestas automáticas no sustituyen las comunicaciones oficiales de la institución.
- No se deben incluir datos personales o sensibles que no sean necesarios.

La transparencia sobre estas limitaciones permite establecer expectativas adecuadas y evita que las personas consideren las respuestas automáticas como decisiones institucionales definitivas.

### 10.8. Conclusión sobre el uso responsable de IA

El desarrollo permitió incorporar mecanismos para limitar las respuestas a la documentación disponible, validar los resultados, diferenciar los errores técnicos de las consultas que requieren revisión y conservar la información del procesamiento.

Las pruebas realizadas con doce consultas permitieron comprobar el funcionamiento de estos mecanismos en el conjunto evaluado. Sin embargo, todavía existen mejoras necesarias para ampliar la evaluación de posibles sesgos, proteger información personal en un entorno real y formalizar la supervisión humana.

Se considera que la inteligencia artificial debe utilizarse como herramienta de apoyo y no como sustituto del criterio humano. La calidad de las respuestas depende de la documentación, de las instrucciones proporcionadas y de los controles aplicados durante el procesamiento.

Por este motivo, la implementación responsable requiere no solamente que el sistema funcione técnicamente, sino también que sus límites sean conocidos, sus resultados puedan revisarse y las personas usuarias reciban información clara sobre su funcionamiento.

## 11. Conclusión del diseño

La solución desarrollada permite integrar Python, n8n y Gemini para gestionar consultas institucionales mediante un flujo automatizado.

La separación de responsabilidades permite que Python controle los archivos, la concurrencia, la validación y la persistencia; n8n coordine el procesamiento; y Gemini interprete las preguntas y genere respuestas basadas exclusivamente en la documentación proporcionada.

Durante el desarrollo se evaluaron diferentes alternativas de procesamiento y se seleccionó una arquitectura de un único Webhook y seis trabajadores simultáneos.

También se compararon dos versiones del workflow, una de cuatro etapas y otra de seis etapas. Los resultados iniciales favorecen a la versión de cuatro etapas por su menor complejidad y el comportamiento observado, aunque se requiere una prueba adicional con el mismo conjunto de consultas para confirmar la comparación.

Las pruebas realizadas permitieron comprobar las funciones principales del prototipo, incluyendo la generación de respuestas fundamentadas, la derivación a revisión humana, la validación del formato JSON, la persistencia de resultados y el tratamiento de errores técnicos.

El diseño prioriza la confiabilidad de las respuestas, la transparencia de las fuentes, la supervisión humana, la conservación de los resultados y el uso responsable de la inteligencia artificial.

---

**Documento:** `docs/diseno.md`  
**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte.  
**Equipo:** Daniel Gallo, Sebastián Arellano y Pedro Leites.  
**Tecnologías:** Python, n8n y Gemini.  
**Estado:** diseño actualizado con las pruebas de quince consultas y las dos versiones del workflow.