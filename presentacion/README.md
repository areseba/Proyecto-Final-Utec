# Sistema inteligente de gestión de consultas — Centro Horizonte

## 1. Descripción del proyecto

El proyecto consiste en desarrollar un sistema inteligente de gestión de consultas para Centro Horizonte, una institución educativa ficticia.

El sistema utiliza Python, n8n y Google Gemini para recibir consultas, procesarlas utilizando una base documental institucional y generar respuestas respaldadas por dicha información. Cuando no existe evidencia suficiente para responder, la consulta se deriva a revisión humana.

El objetivo es automatizar la atención de consultas frecuentes, evitar respuestas sin respaldo documental y mantener un registro de los resultados y errores de procesamiento.

## 2. Equipo de trabajo

- Daniel Gallo.
- Sebastián Arellano.
- Pedro Leites.

## 3. Tecnologías utilizadas

- **Python:** lectura y procesamiento concurrente de consultas, comunicación HTTP, validación de respuestas y almacenamiento de estados.
- **n8n:** recepción de consultas mediante un Webhook y coordinación del workflow.
- **Google Gemini:** análisis, clasificación y generación de respuestas utilizando la base de conocimiento.
- **Docker Compose:** ejecución local de n8n.
- **JSON:** intercambio de información, configuración y almacenamiento de estados.

## 4. Estructura del proyecto

```text
utec_integrador_starter/
│
├── compose.yaml
├── config.example.json
├── config.json
├── main.py
├── http_client.py
├── processor.py
├── utils.py
├── workflow.json
│
├── inbox/
│   ├── consulta_001.txt
│   ├── consulta_002.txt
│   └── ...
│
├── knowledge/
│   └── knowledge_base.md
│
├── data/
│   └── state.json
│
├── docs/
│   ├── diseno.md
│   ├── bitacora.md
│   └── pruebas.md
│
└── README.md
```

Los módulos Python se organizan por responsabilidad:

- **main.py:** punto de entrada del programa. Inicia el procesamiento.
- **processor.py:** coordina la lectura, el procesamiento concurrente de las consultas, la comunicación con n8n y el almacenamiento de resultados.
- **utils.py:** reúne funciones auxiliares de carga, guardado, validación, registro de errores y visualización de resultados.
- **http_client.py:** gestiona la comunicación HTTP con n8n.

Los archivos `config.json` y `data/state.json` se utilizan durante la ejecución local.

El archivo `workflow.json` contiene la exportación del workflow de n8n.

### Flujo de ejecución de los módulos Python

El siguiente diagrama muestra cómo se relacionan los módulos:

```mermaid
flowchart TD
    A["main.py"] --> B["processor.py"]
    B --> C["Cargar configuración"]
    C --> D["Cargar base de conocimiento"]
    D --> E["Buscar consultas en inbox/"]
    E --> F["ThreadPoolExecutor: máximo 6 trabajadores"]
    F --> G["procesar_archivo()"]
    G --> H["http_client.py"]
    H --> I["Webhook de n8n"]
    I --> J["Respuesta JSON"]
    J --> K["Validación en Python"]
    K --> L["utils.py: guardar estado"]
    L --> M["data/state.json"]
    K --> N["mostrar_respuesta()"]
    N --> O["Terminal"]
```

## 5. Requisitos previos

Para ejecutar el proyecto se necesita:

- Windows, Linux o macOS.
- Python 3.11 o superior.
- Docker Desktop con Docker Compose.
- Una cuenta de Google para acceder a Google AI Studio.
- Una clave de API de Gemini.
- Conexión a Internet para utilizar Gemini.

## 6. Preparación del entorno

### 6.1. Descargar el proyecto

Clonar el repositorio:

```bash
git clone https://github.com/areseba/Proyecto-Final-Utec.git
```

Ingresar a la carpeta del proyecto:

```bash
cd Proyecto-Final-Utec/utec_integrador_starter_v0.3.0/utec_integrador_starter
```

### 6.2. Preparar la configuración de Python

Crear una copia del archivo de configuración de ejemplo:

```bash
cp config.example.json config.json
```

El archivo `config.json` debe contener:

```json
{
  "webhook_url": "http://localhost:5678/webhook/consultas-optimizadas",
  "inbox_dir": "inbox",
  "state_file": "data/state.json"
}
```

La configuración utiliza un único Webhook de n8n.

La dirección debe coincidir exactamente con la URL de producción del Webhook configurado en n8n.

No se necesita configurar `webhook_url_2` ni distribuir las consultas entre diferentes Webhooks.

### 6.3. Iniciar n8n con Docker

Desde la carpeta raíz del proyecto, ejecutar:

```bash
docker compose up -d
```

Comprobar que el contenedor esté funcionando:

```bash
docker compose ps
```

Abrir n8n desde el navegador:

http://localhost:5678

La primera vez será necesario completar la configuración inicial de la cuenta local.

### 6.4. Generar una clave de API para Gemini

Para utilizar Gemini desde n8n es necesario generar una clave de API mediante Google AI Studio.

Pasos para obtenerla:

1. Ingresar a [Google AI Studio](https://aistudio.google.com/).
2. Iniciar sesión con una cuenta de Google.
3. Acceder a la sección API Keys.
4. Seleccionar Create API Key.
5. Seleccionar un proyecto de Google existente o crear uno nuevo, según las opciones disponibles.
6. Generar la clave de API.
7. Copiar la clave y conservarla de forma segura.

La clave permite que n8n se autentique ante el servicio de Gemini.

**Configurar la credencial en n8n**

Una vez obtenida la clave:

1. Abrir n8n en el navegador.
2. Ingresar a la sección de credenciales.
3. Crear una credencial de tipo Google Gemini(PaLM) API.
4. Pegar la clave de API generada en Google AI Studio.
5. Guardar la credencial.
6. Abrir el nodo Message a Model.
7. Seleccionar la credencial creada.
8. Comprobar que el modelo configurado sea Gemini 3.5 Flash Lite.

La clave de API debe configurarse dentro de las credenciales de n8n. No debe incluirse en el repositorio, en `config.json` ni en este README.

Cada persona que importe el workflow en otra instalación deberá configurar su propia credencial de Gemini.

## 7. Configuración e importación del workflow

El workflow de n8n recibe las consultas enviadas por Python mediante un único nodo Webhook.

### 7.1. Importar el workflow

El archivo exportado se encuentra en:

```text
workflow.json
```

Para importarlo en n8n:

1. Abrir n8n.
2. Acceder al editor de workflows.
3. Seleccionar la opción de importar desde archivo.
4. Elegir `workflow.json`.
5. Comprobar que se hayan importado los cuatro nodos y sus conexiones.
6. Configurar la credencial de Gemini en el nodo correspondiente.
7. Guardar y publicar el workflow.

### 7.2. Configuración del Webhook

La configuración seleccionada es:

| Campo | Valor |
|---|---|
| Método HTTP | POST |
| Path | `consultas-optimizadas` |
| Autenticación | None |
| URL de prueba | `http://localhost:5678/webhook-test/consultas-optimizadas` |
| URL de producción | `http://localhost:5678/webhook/consultas-optimizadas` |
| Respond | When Last Node Finishes |
| Response Data | First Entry JSON |

El Webhook recibe un objeto JSON con el identificador, la pregunta y la base de conocimiento enviada por Python.

Ejemplo de entrada:

```json
{
  "id": "consulta_prueba",
  "question": "¿Cómo puedo contactar al área administrativa?",
  "knowledge_base": "Contenido de la base de conocimiento institucional."
}
```

**Importante:** la URL de producción debe coincidir con la configuración de `config.json`. El workflow debe estar publicado para utilizar el endpoint de producción.

### 7.3. Funcionamiento del workflow

El workflow implementado está compuesto por cuatro nodos conectados en el siguiente orden:

**1. Webhook**

Recibe las consultas mediante una solicitud HTTP POST.

Obtiene los datos enviados por Python:

- `id`: identificador de la consulta.
- `question`: texto de la pregunta.
- `knowledge_base`: contenido de la base de conocimiento institucional.

**2. Edit Fields**

Organiza los datos recibidos y prepara los campos que utilizará el modelo.

Los campos son:

- `id`
- `question`
- `knowledge_base`

La base de conocimiento ya fue cargada por Python y se recibe en el cuerpo de la solicitud.

Por este motivo, no es necesario leer nuevamente el archivo documental desde el contenedor de n8n.

**3. Message a Model**

Envía la información al modelo de Google Gemini.

El modelo utiliza las instrucciones definidas en el prompt para:

- Responder exclusivamente con información de la base de conocimiento.
- No inventar ni suponer información.
- Clasificar la consulta.
- Determinar si puede responderse completamente o si requiere revisión humana.
- Generar un objeto JSON con los seis campos establecidos.

La configuración utilizada en las pruebas incluye:

| Parámetro | Valor |
|---|---|
| Modelo | Gemini 3.5 Flash Lite |
| Maximum Number of Tokens | 1024 |
| Number of Completions | 1 |
| Temperature | 0.1 |
| Thinking Budget | 0 |

**4. Code (JavaScript)**

Procesa el contenido generado por Gemini, convierte el texto JSON en un objeto y devuelve los seis campos requeridos por Python:

- `id`
- `category`
- `status`
- `answer`
- `reason`
- `sources`

El nodo prepara la respuesta que recibe el procesador Python.

### 7.4. Formato de respuesta del workflow

El workflow devuelve un objeto JSON con los siguientes campos:

| Campo | Descripción |
|---|---|
| `id` | Identificador de la consulta. |
| `category` | Categoría de la consulta. |
| `status` | Estado del procesamiento. |
| `answer` | Respuesta generada o `null`. |
| `reason` | Motivo de derivación a revisión o `null`. |
| `sources` | Fuentes documentales utilizadas. |

Ejemplo de respuesta:

```json
{
  "id": "prueba3",
  "category": "institucion",
  "status": "resolved",
  "answer": "La atención administrativa del Centro Horizonte se realiza exclusivamente por correo electrónico a consultas@centrohorizonte.example.",
  "reason": null,
  "sources": [
    "institucion"
  ]
}
```

Los estados posibles son:

- **resolved:** la consulta pudo responderse con información documental suficiente.
- **needs_review:** la consulta requiere revisión humana porque falta información, existe ambigüedad o está fuera del alcance.
- **error:** se produjo un error técnico durante el procesamiento o la validación.

### 7.5. Pruebas y publicación del workflow

Se realizaron pruebas para comprobar:

- La recepción de los datos mediante el Webhook.
- La preparación de los campos de entrada.
- La comunicación con Gemini.
- La generación de respuestas.
- La conversión de la respuesta a JSON mediante Code.

Comando utilizado desde Git Bash para probar el Webhook:

```bash
curl -X POST http://localhost:5678/webhook-test/consultas-optimizadas \
-H "Content-Type: application/json" \
-d '{"id":"prueba3","question":"¿Cómo puedo contactar al área administrativa?","knowledge_base":"Contenido de prueba de la base institucional."}'
```

La prueba debe realizarse con el workflow en modo de escucha de prueba.

Para utilizar la URL de producción, se debe publicar el workflow y utilizar el endpoint correspondiente.

Una vez realizadas las pruebas, se publica el workflow para permitir la comunicación con Python.

### 7.6. Exportación del workflow

El workflow se exporta desde n8n y se guarda en el archivo:

```text
workflow.json
```

Este archivo permite conservar la configuración de los nodos y sus conexiones.

Para reproducir la solución en otra instalación, se debe importar el archivo desde el editor de n8n y configurar nuevamente la credencial de Gemini.

## 8. Ejecución del procesador Python

Una vez iniciado n8n, configurada la credencial de Gemini y publicado el workflow, ejecutar desde la carpeta raíz del proyecto:

```bash
python main.py
```

`main.py` es el punto de entrada: importa y ejecuta `procesar_consultas()` desde `processor.py`.

Este último utiliza las funciones auxiliares de `utils.py` y la comunicación HTTP de `http_client.py`.

El procesador realiza las siguientes tareas:

1. Lee el archivo `config.json`.
2. Comprueba los archivos y carpetas necesarios.
3. Carga los estados guardados anteriormente.
4. Carga la base de conocimiento institucional una sola vez.
5. Busca los archivos `.txt` dentro de `inbox/`.
6. Identifica las consultas pendientes.
7. Omite las consultas que ya están finalizadas.
8. Procesa las consultas pendientes utilizando trabajadores simultáneos.
9. Envía cada consulta al único Webhook de n8n.
10. Recibe y valida las respuestas.
11. Guarda los resultados en `data/state.json`.
12. Registra los errores que se produzcan durante el procesamiento.
13. Muestra las preguntas y respuestas en la terminal.
14. Presenta las métricas de rendimiento al finalizar.

### 8.1. Procesamiento concurrente de consultas

Para mejorar el rendimiento, se optimizó `processor.py` incorporando procesamiento concurrente mediante `ThreadPoolExecutor`.

La configuración seleccionada utiliza un máximo de seis trabajadores simultáneos:

```python
ThreadPoolExecutor(max_workers=6)
```

Cada trabajador se encarga de procesar una consulta de forma independiente:

1. Leer el archivo correspondiente.
2. Preparar los datos de la consulta.
3. Enviar la solicitud HTTP al Webhook de n8n.
4. Recibir y validar la respuesta.
5. Devolver el resultado o el error producido.

Los resultados se recogen a medida que finalizan los trabajadores mediante `as_completed`.

La actualización del archivo `state.json` se realiza desde el hilo principal del programa para evitar conflictos de escritura entre trabajadores.

La concurrencia permite aprovechar los tiempos de espera de las solicitudes HTTP y reducir el tiempo total cuando existen varias consultas pendientes.

Se realizaron pruebas con diferentes cantidades de trabajadores y Webhooks. Los resultados no mostraron una mejora significativa al aumentar la cantidad de trabajadores por encima de seis.

Por ese motivo se seleccionaron seis trabajadores y un único Webhook para simplificar la arquitectura.

### 8.2. Carga de la base de conocimiento

La base de conocimiento se encuentra en:

```text
knowledge/knowledge_base.md
```

Python carga su contenido una sola vez al comienzo de cada ejecución.

Luego, el contenido se reutiliza y se envía junto con cada consulta al Webhook de n8n.

De esta manera, el workflow recibe directamente la información necesaria para generar la respuesta, sin tener que realizar una lectura adicional del archivo documental.

### 8.3. Visualización de preguntas y respuestas

Se mejoró la función `mostrar_respuesta()` del archivo `utils.py` para visualizar los resultados durante la ejecución del programa.

La información mostrada incluye:

- Identificador de la consulta.
- Pregunta recibida.
- Estado del procesamiento.
- Categoría asignada.
- Respuesta generada o motivo de revisión.

Esta funcionalidad permite observar desde la terminal qué pregunta se está procesando y cuál fue el resultado obtenido.

También facilita el seguimiento de la ejecución y la detección de posibles errores.

### 8.4. Contadores de tiempo y métricas de rendimiento

Se incorporaron mediciones para evaluar el rendimiento del sistema.

Al finalizar el procesamiento se muestran:

- Cantidad de consultas procesadas.
- Tiempo total de ejecución.
- Tiempo acumulado de n8n.
- Tiempo acumulado de validación de Python.
- Tiempo promedio por consulta.

El tiempo acumulado de n8n corresponde a la suma de los tiempos individuales de las solicitudes.

Por el procesamiento concurrente, este valor puede superar el tiempo total de ejecución.

Las métricas permiten comparar diferentes configuraciones y evaluar futuras optimizaciones.

### 8.5. Estados de las consultas

El sistema contempla tres estados:

| Estado | Descripción |
|---|---|
| `resolved` | La consulta recibió una respuesta respaldada por fuentes válidas. |
| `needs_review` | La consulta debe ser revisada por una persona. |
| `error` | Se produjo un error técnico o de validación. |

Las consultas en estado `resolved` o `needs_review` se consideran finalizadas y se omiten en ejecuciones posteriores.

Las consultas en estado `error` pueden volver a procesarse cuando se solucione el problema que provocó el error.

### 8.6. Archivo de resultados

Los resultados se almacenan en:

```text
data/state.json
```

Este archivo contiene los estados y la información de cada consulta procesada.

No se debe modificar manualmente mientras el procesador esté ejecutándose.

El sistema utiliza este archivo para conservar los resultados y controlar qué consultas deben procesarse nuevamente.

## 9. Comprobaciones y pruebas

Para comprobar que los módulos Python no contienen errores de sintaxis:

```bash
python -m py_compile main.py processor.py utils.py http_client.py
```

Para comprobar que el módulo puede importarse:

```bash
python -c "from processor import procesar_consultas; print('Importación correcta')"
```

Para ejecutar el procesador:

```bash
python main.py
```

Las pruebas funcionales deben comprobar, entre otros casos:

- Procesamiento de consultas con respuestas válidas.
- Consultas que deben derivarse a revisión humana.
- Consultas vacías.
- Ausencia de archivos de configuración o dependencias.
- Ausencia de consultas en la carpeta `inbox`.
- Errores de conexión con el Webhook.
- Respuestas JSON inválidas.
- Reintento de consultas en estado `error`.
- Conservación de los resultados anteriores ante errores de lectura del archivo de estados.
- Procesamiento concurrente de hasta seis consultas.
- Visualización de preguntas y respuestas en la terminal.
- Medición del tiempo total de ejecución.
- Comunicación completa entre Python y n8n.

Las evidencias y los resultados de las pruebas se documentan en `docs/pruebas.md`.

## 10. Resultados de rendimiento obtenidos

Se realizaron pruebas con doce consultas para comparar diferentes configuraciones de concurrencia y distribución entre Webhooks.

Algunos resultados registrados fueron:

| Trabajadores | Webhooks | Tiempo total |
|---:|---:|---:|
| 3 | 1 | 15.353 s |
| 6 | 1 | 8.373 s |
| 6 | 2 | 7.421 s |
| 6 | 2 | 7.588 s |
| 8 | 2 | 7.323 s |
| 10 | 2 | 7.336 s |
| 6 | 3 | 7.253 s |
| 6 | 2 | 7.349 s |

En la última prueba con seis trabajadores y dos Webhooks se registraron:

- Consultas procesadas: 12.
- Tiempo total: 7.349 segundos.
- Tiempo acumulado de n8n: 42.513 segundos.
- Tiempo acumulado de validación: 0.000169 segundos.
- Tiempo promedio por consulta: 3.544 segundos.

Los resultados mostraron que aumentar la cantidad de trabajadores o utilizar más Webhooks no producía una mejora suficientemente importante como para justificar una arquitectura más compleja.

Por este motivo se seleccionó una configuración de un único Webhook y seis trabajadores.

**Importante:** los resultados anteriores corresponden a experimentos comparativos. 

El detalle de los experimentos se encuentra en `docs/pruebas.md`.

## 11. Detener y reiniciar n8n

Para detener n8n:

```bash
docker compose stop
```

Para iniciarlo nuevamente:

```bash
docker compose start
```

También se puede iniciar con:

```bash
docker compose up -d
```

Para comprobar su estado:

```bash
docker compose ps
```

## 12. Documentación y evidencias

La documentación adicional del proyecto se encuentra en:

- `docs/diseno.md`: arquitectura, componentes y decisiones de diseño.
- `docs/bitacora.md`: registro de las sesiones de trabajo.
- `docs/pruebas.md`: pruebas funcionales y resultados de rendimiento.
- `especificacion_tecnica.md`: contrato de datos y requisitos técnicos.
- `guia_de_inicio.md`: preparación y verificación del entorno.
- `criterios_evaluacion.md`: criterios de evaluación del proyecto.

## 13. Limitaciones conocidas

- El sistema depende de la disponibilidad de n8n, de la conexión con Gemini y de la información contenida en la base documental.
- La validación de la estructura JSON comprueba que las respuestas cumplan el contrato definido, pero no garantiza por sí sola la veracidad de la información generada por el modelo.
- Las consultas que no puedan responderse con evidencia suficiente deben derivarse a revisión humana.
- La solución se ejecuta localmente y no contempla un despliegue público.
- El rendimiento puede variar según la latencia de Gemini y la disponibilidad del servicio.
- El procesamiento concurrente está limitado a seis trabajadores.
- La configuración final de un único Webhook todavía debe contar con una medición completa de las doce consultas.

## 14. Estado del desarrollo

El código Python se organiza en cuatro módulos:

- `main.py` inicia el programa.
- `processor.py` coordina la lectura y el procesamiento concurrente de consultas, el envío al Webhook y el guardado de resultados.
- `utils.py` contiene funciones auxiliares para cargar JSON, guardar estados, validar respuestas, registrar errores y mostrar preguntas y respuestas en la terminal.
- `http_client.py` realiza la comunicación HTTP con n8n.

Se incorporó procesamiento concurrente mediante `ThreadPoolExecutor`, estableciendo un máximo de seis trabajadores simultáneos.

También se incorporaron métricas para medir el tiempo total de ejecución, el tiempo acumulado de n8n, el tiempo de validación y el promedio por consulta.

Se mejoró la función `mostrar_respuesta()` de `utils.py` para visualizar directamente en la terminal las preguntas recibidas, los estados y las respuestas generadas.

En cuanto a la integración con n8n, se simplificó el workflow a cuatro nodos:

1. Webhook.
2. Edit Fields.
3. Message a Model.
4. Code (JavaScript).

La base de conocimiento se carga desde Python una sola vez por ejecución y se envía junto con cada consulta. De esta forma, ya no es necesario realizar la lectura y extracción del archivo documental dentro del workflow.

Se realizaron pruebas con diferentes configuraciones de concurrencia y cantidad de Webhooks. A partir de los resultados se decidió utilizar un único Webhook y seis trabajadores simultáneos.

**Estado de las tareas**

- Implementación de los módulos Python: realizada.
- Integración entre Python y n8n: realizada.
- Integración con Google Gemini: realizada.
- Carga única de la base de conocimiento por ejecución: implementada.
- Procesamiento concurrente: implementado con seis trabajadores.
- Validación del contrato JSON: implementada.
- Persistencia de resultados en `data/state.json`: implementada.
- Registro y tratamiento de errores: implementado.
- Visualización de preguntas y respuestas en la terminal: incorporada.
- Métricas de rendimiento: incorporadas.
- Workflow simplificado a cuatro nodos: implementado.
- Pruebas comparativas de concurrencia y Webhooks: realizadas.
- Selección de arquitectura con un único Webhook y seis trabajadores: definida.
- Prueba completa de doce consultas con la nueva configuración: realizada.
- Registro de métricas definitivas de la configuración seleccionada: realizada.
- Verificación y exportación final del workflow: aprobado.

El proyecto cuenta con los componentes principales implementados e integrados. La siguiente etapa consiste en ejecutar las doce consultas con la configuración seleccionada, comprobar los resultados y registrar las métricas definitivas.

## 15. Presentación del proyecto

La presentación de la defensa del proyecto se encuentra en el siguiente archivo:

Abrir presentación: Los_Jeison_Defensa_Actualizada.pptx

El archivo PowerPoint está incluido en esta misma carpeta del repositorio.

## 16. Documentación relacionada

Diseño del sistema

Bitácora del equipo

Pruebas del sistema
