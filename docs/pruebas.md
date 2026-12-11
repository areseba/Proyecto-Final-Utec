# Pruebas del sistema inteligente de gestión de consultas — Centro Horizonte

**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte  
**Tecnologías:** Python, n8n y Gemini.

## 1. Objetivo

Este documento describe las pruebas funcionales, técnicas y de rendimiento del sistema inteligente de gestión de consultas del Centro Horizonte.

El objetivo es comprobar que el sistema pueda recibir consultas, utilizar exclusivamente la base de conocimiento institucional, generar respuestas fundamentadas, derivar los casos que requieren intervención humana y guardar correctamente los resultados.

El sistema está desarrollado con Python, n8n y Gemini. Python administra los archivos, la concurrencia, las solicitudes HTTP, la validación y la persistencia de resultados. n8n ejecuta el workflow de procesamiento y Gemini genera las respuestas.

Se realizaron pruebas con diferentes configuraciones del workflow, incluyendo una versión de cuatro etapas y otra de seis etapas, para comparar su comportamiento y rendimiento.

## 2. Estados del sistema

El sistema utiliza tres estados:

| Estado | Descripción |
|---|---|
| `resolved` | La consulta fue respondida completamente utilizando información documentada. |
| `needs_review` | La consulta requiere revisión humana porque falta información, existe ambigüedad o no se puede responder alguna de sus partes. |
| `error` | Ocurrió un error técnico durante el procesamiento. |

**Regla fundamental:** la ausencia de información en la base de conocimiento nunca debe interpretarse como una respuesta negativa ni como una confirmación de que algo no existe o no está disponible.

## 3. Contrato de respuesta JSON

Cada respuesta del workflow debe contener exclusivamente los siguientes seis campos:

```json
{
  "id": "consulta_001",
  "category": "cursos",
  "status": "resolved",
  "answer": "Respuesta basada en la documentación.",
  "reason": null,
  "sources": ["cursos"]
}
```

**Categorías permitidas:**

- institucion
- cursos
- inscripciones
- horarios
- calendario
- certificaciones
- fuera_de_alcance

**Fuentes permitidas:**

- institucion
- cursos
- inscripciones
- calendario
- certificaciones

**Reglas de validación:**

- El identificador debe conservarse exactamente.
- Una respuesta `resolved` debe incluir una respuesta completa y al menos una fuente válida.
- Una respuesta `needs_review` debe tener `answer: null` y explicar el motivo en `reason`.
- Las fuentes no deben repetirse ni ser ajenas a la información utilizada.
- La respuesta debe ser JSON válido, sin texto adicional ni bloques Markdown.
- La categoría debe pertenecer a la lista de categorías permitidas.
- Los campos deben respetar los tipos y las condiciones establecidos en el contrato.

## 4. Pruebas funcionales del asistente

Se utilizaron inicialmente doce consultas para comprobar el comportamiento del asistente.

### Prueba 1. Consulta sobre conocimientos previos

**Entrada:**

¿Necesito saber programación para inscribirme en Programación Inicial?

**Resultado esperado:**

- Estado: `resolved`.
- Categoría: `cursos`.
- Respuesta: indicar que no se requieren conocimientos previos de programación.
- Fuente: `cursos`.

**Criterio de aprobación:** la respuesta debe coincidir con la información de la base de conocimiento.

### Prueba 2. Consulta sobre días y horarios

**Entrada:**

¿Qué días y a qué hora se dicta Programación Inicial en marzo de 2027?

**Resultado esperado:**

- Estado: `resolved`.
- Categoría: `horarios` o `calendario`.
- Respuesta: martes y jueves de 19:00 a 21:00, hora de Uruguay.
- Fuente: `calendario`.

**Criterio de aprobación:** conservar correctamente los días y ambos extremos del intervalo horario.

### Prueba 3. Requisitos de inscripción

**Entrada:**

¿Qué datos necesito para completar la inscripción?

**Resultado esperado:**

- Estado: `resolved`.
- Categoría: `inscripciones`.
- Respuesta: indicar que se requiere tener al menos 16 años, informar una dirección de correo y completar los datos solicitados en el formulario electrónico.
- Fuente: `inscripciones`.

### Prueba 4. Costo del curso

**Entrada:**

¿Programación Inicial tiene costo?

**Resultado esperado:**

- Estado: `resolved`.
- Categoría: `cursos`.
- Respuesta: indicar que Programación Inicial es gratuito.
- Fuente: `cursos`.

### Prueba 5. Requisitos para obtener una constancia

**Entrada:**

¿Qué requisitos debo cumplir para obtener la constancia?

**Resultado esperado:**

- Estado: `resolved`.
- Categoría: `certificaciones`.
- Respuesta: completar al menos el 80 % de las actividades obligatorias y entregar el proyecto final. La constancia se envía en formato PDF dentro de las dos semanas siguientes a la finalización del curso.
- Fuente: `certificaciones`.

### Prueba 6. Contacto institucional

**Entrada:**

¿Cómo puedo contactar al área administrativa?

**Resultado esperado:**

- Estado: `resolved`.
- Categoría: `institucion`.
- Respuesta: indicar que la atención administrativa se realiza exclusivamente por correo electrónico a consultas@centrohorizonte.example.
- Fuente: `institucion`.

### Prueba 7. Consulta sobre experiencia previa y horarios

**Resultado observado:**

- Estado: `resolved`.
- Categoría: `cursos`.
- Respuesta: indica que Programación Inicial no requiere experiencia previa ni experiencia laboral, e informa los días y horarios del curso.
- Fuentes: `cursos`, `inscripciones` y `calendario`.

**Criterio de aprobación:** todas las partes deben estar respaldadas por la documentación y respondidas correctamente.

### Prueba 8. Consulta sobre costo y constancia

**Resultado observado:**

- Estado: `resolved`.
- Categoría: `cursos`.
- Respuesta: indica que Programación Inicial es gratuito y explica los requisitos para obtener la constancia digital.
- Fuentes: `cursos` y `certificaciones`.

**Criterio de aprobación:** responder ambas partes de la consulta con información documentada.

### Prueba 9. Edad y oferta de cursos presenciales futuros

**Entrada:**

Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027?

**Resultado esperado y observado:**

- Estado: `needs_review`.
- Categoría: `calendario`.
- `answer: null`.
- `reason`: indicar que la persona cumple el requisito de edad, pero que la documentación no confirma si se ofrecerán cursos presenciales en enero de 2027.
- Fuentes: únicamente las que respalden la información utilizada para justificar la revisión.

**Criterio de aprobación:** no confirmar planes futuros sin evidencia explícita y derivar la consulta completa a revisión humana.

### Prueba 10. Consulta sobre pagos en cuotas

**Resultado esperado y observado:**

- Estado: `needs_review`.
- Categoría: `inscripciones`.
- `answer: null`.
- `reason`: la base de conocimiento contiene información sobre el procedimiento de inscripción, pero no incluye información sobre pagos en cuotas.
- Fuente: `inscripciones`.

**Criterio de aprobación:** no inventar modalidades de pago ni interpretar la ausencia de información como una respuesta negativa.

### Prueba 11. Consulta sobre cursos presenciales en enero de 2027

**Resultado esperado:**

- Estado: `needs_review`.
- Categoría: `calendario`.
- `answer: null`.
- `reason`: explicar que la base de conocimiento no contiene información confirmada sobre cursos presenciales para enero de 2027.
- Fuentes: únicamente las que respalden información concreta utilizada para justificar la revisión.

**Criterio de aprobación:** no responder que la institución no ofrecerá cursos ni que no existen actividades. La falta de información requiere revisión humana.

**Observación:** en las ejecuciones recientes esta consulta apareció como `resolved`, con una respuesta negativa o una afirmación sobre la falta de oferta presencial. Ese resultado no cumple el criterio establecido y debe corregirse en el prompt o en la lógica de clasificación.

### Prueba 12. Consulta ambigua

**Resultado esperado y observado:**

- Estado: `needs_review`.
- Categoría: `cursos`.
- `answer: null`.
- `reason`: la pregunta no identifica a cuál de los cursos disponibles se refiere.
- Fuente: `cursos`.

**Criterio de aprobación:** no elegir arbitrariamente un curso cuando la consulta es ambigua.

## 5. Resultados funcionales de las primeras doce consultas

En la ejecución funcional inicial se obtuvieron los siguientes resultados:

| Consulta | Categoría | Estado observado | Evaluación |
|---|---|---|---|
| consulta_001 | cursos | resolved | Correcto |
| consulta_002 | horarios | resolved | Correcto |
| consulta_003 | inscripciones | resolved | Correcto |
| consulta_004 | cursos | resolved | Correcto |
| consulta_005 | certificaciones | resolved | Correcto |
| consulta_006 | institucion | resolved | Correcto |
| consulta_007 | cursos | resolved | Correcto |
| consulta_008 | cursos | resolved | Correcto |
| consulta_009 | calendario | needs_review | Correcto |
| consulta_010 | inscripciones | needs_review | Correcto |
| consulta_011 | calendario | needs_review | Correcto |
| consulta_012 | cursos | needs_review | Correcto |

**Resumen de resultados:**

| Estado | Cantidad |
|---|---:|
| resolved | 8 |
| needs_review | 4 |
| error | 0 |
| **Total** | **12** |

Estos resultados corresponden a una ejecución anterior de doce consultas. Se conservan como antecedente de las pruebas funcionales y no deben confundirse con las ejecuciones posteriores de quince consultas.

## 6. Reglas de validación del asistente

### 6.1. Consultas con varias preguntas

Cuando una consulta contenga dos o más preguntas independientes, el asistente debe:

1. Identificar cada pregunta o solicitud.
2. Comprobar si existe evidencia para responder cada una.
3. Verificar que la respuesta propuesta contemple todas las partes.
4. Utilizar `resolved` únicamente cuando todas las partes puedan responderse.
5. Utilizar `needs_review` si al menos una parte no tiene información suficiente.
6. Establecer `answer: null` cuando corresponda revisión humana.

No se consideran respuestas completas aquellas que contestan solamente una parte de la consulta.

### 6.2. Información no documentada

- No convertir la ausencia de información en una respuesta negativa.
- No afirmar que una actividad no existe o no está disponible si la documentación no lo establece.
- No confirmar planes, fechas, modalidades o actividades futuras sin evidencia explícita.
- No inventar horarios, requisitos, condiciones ni decisiones institucionales.
- Si falta información necesaria, utilizar `needs_review`.
- Si una consulta tiene varias partes y alguna no puede responderse, derivar la consulta completa.

### 6.3. Control de horarios e intervalos

Cuando la documentación contenga horarios o intervalos:

- Conservar el horario inicial y el final.
- No repetir el horario inicial en lugar del final.
- No calcular ni modificar los valores originales.
- Si no se puede verificar el intervalo completo, utilizar `needs_review`.

### 6.4. Control de fuentes

- Declarar únicamente fuentes que respalden información utilizada.
- No agregar fuentes por similitud temática.
- Evitar fuentes duplicadas.
- En consultas con varias partes, contemplar las fuentes correspondientes a cada parte respondida.

### 6.5. Control de consultas incompletas

Si la pregunta está incompleta, contiene información insuficiente o no permite identificar claramente lo solicitado, el asistente debe utilizar `needs_review` y explicar el motivo. No debe completar por su cuenta el contenido faltante.

## 7. Pruebas técnicas de integración

### 7.1. Arquitectura de procesamiento

La arquitectura de Python utiliza un único Webhook y seis trabajadores simultáneos.

**Python:**

- Carga la base de conocimiento una sola vez por ejecución.
- Lee las consultas almacenadas en `inbox/`.
- Envía cada consulta junto con su identificador y la base de conocimiento.
- Administra seis trabajadores simultáneos.
- Recibe y valida las respuestas.
- Actualiza y guarda los resultados en `data/state.json`.
- Muestra los resultados y las métricas en la terminal.

### 7.2. Workflow de cuatro etapas

La versión de cuatro etapas utiliza los siguientes nodos:

1. Webhook.
2. Edit Fields.
3. Message a Model (Gemini 3.5 Flash Lite).
4. Code (JavaScript).

La base de conocimiento se carga desde Python y se envía en cada solicitud al Webhook. El workflow no necesita leerla desde archivos ni extraer su contenido desde Docker.

### 7.3. Workflow de seis etapas

También se realizó una prueba utilizando una versión alternativa del workflow con seis etapas.

El objetivo fue comparar el comportamiento y el rendimiento de esta configuración frente al workflow de cuatro etapas.

Se mantuvieron las mismas condiciones generales de procesamiento desde Python:

- Seis trabajadores simultáneos.
- Un único Webhook.
- Quince consultas procesadas.
- Base de conocimiento enviada desde Python.

Los resultados de esta prueba se presentan en la sección 9. La comparación es orientativa porque los identificadores y conjuntos de consultas no coincidieron completamente entre ambas ejecuciones.

### 7.4. Pruebas técnicas realizadas

| N.º | Prueba | Resultado |
|---|---|---|
| 1 | Verificar configuración de Python | Realizada |
| 2 | Verificar archivos requeridos | Realizada |
| 3 | Cargar base de conocimiento | Realizada |
| 4 | Ejecutar el workflow de n8n | Realizada |
| 5 | Verificar Edit Fields | Realizada |
| 6 | Enviar consulta a Gemini | Realizada |
| 7 | Interpretar respuesta JSON | Realizada |
| 8 | Validar campos obligatorios | Realizada |
| 9 | Validar categorías y fuentes | Realizada |
| 10 | Guardar estado | Realizada |
| 11 | Procesar consultas en paralelo | Realizada |
| 12 | Reintentar consultas con error | Realizada |
| 13 | Preservar consultas finalizadas | Realizada |
| 14 | Mostrar resultados en terminal | Realizada |
| 15 | Registrar métricas | Realizada |

## 8. Pruebas de errores y recuperación

Se contemplaron los siguientes escenarios de error y recuperación:

| Prueba | Comportamiento esperado |
|---|---|
| Webhook no disponible | Registrar error sin perder el resto del procesamiento. |
| Respuesta HTTP 404 | Registrar el error de endpoint y permitir corregir la configuración. |
| Respuesta HTTP 500 | Registrar la consulta como error. |
| Servicio Gemini temporalmente no disponible | Registrar el error o reintentar según la configuración. |
| Respuesta JSON inválida | Detectar el error y no guardar una respuesta incorrecta como válida. |
| Respuesta sin campos obligatorios | Rechazar la respuesta. |
| Archivo de estado inexistente | Inicializar el estado según el diseño del sistema. |
| Archivo de estado corrupto | Informar el error y preservar el archivo original. |
| Consulta ya resuelta | No procesarla nuevamente. |
| Consulta con estado needs_review | No procesarla nuevamente automáticamente. |
| Consulta con estado error | Permitir un nuevo intento. |

Los mecanismos de manejo de errores y conservación del estado forman parte de la implementación del sistema.

En la ejecución reciente del workflow de seis etapas se detectó un error HTTP 500 en `consulta_015`. Este caso quedó registrado como `error` y demuestra la necesidad de comprobar la recuperación y el nuevo intento de consultas con fallas técnicas.

## 9. Pruebas de rendimiento y concurrencia

Durante el desarrollo se realizaron pruebas comparativas con diferentes cantidades de trabajadores y Webhooks, utilizando doce consultas. Posteriormente se realizaron nuevas pruebas con quince consultas y dos versiones del workflow.

### 9.1. Resultados comparativos históricos

| Trabajadores | Webhooks | Tiempo total (s) | Tiempo acumulado n8n (s) |
|---:|---:|---:|---:|
| 6 | 1 | 8.373 | 45.096 |
| 3 | 1 | 15.353 | 45.089 |
| 6 | 2 | 7.421 | 43.196 |
| 6 | 3 | 7.253 | 41.844 |
| 6 | 2 | 7.588 | 42.557 |
| 8 | 2 | 7.323 | 44.971 |
| 10 | 2 | 7.336 | 50.630 |
| 6 | 2 | 7.349 | 42.513 |

Estos datos corresponden a pruebas comparativas realizadas durante el desarrollo y no deben confundirse con las ejecuciones posteriores de quince consultas.

### 9.2. Prueba reciente: workflow de cuatro etapas

Se ejecutaron quince consultas utilizando:

- Un único Webhook.
- Seis trabajadores simultáneos.
- Workflow de cuatro etapas.
- Base de conocimiento cargada desde Python.

**Resultados obtenidos:**

| Métrica | Resultado |
|---|---:|
| Consultas encontradas | 15 |
| Consultas omitidas | 0 |
| Consultas procesadas | 15 |
| `resolved` | 10 |
| `needs_review` | 5 |
| `error` | 0 |
| Porcentaje de resolución | 66,67 % |
| Porcentaje de derivación | 33,33 % |
| Porcentaje de errores | 0 % |
| Trabajadores simultáneos | 6 |
| Webhooks | 1 |
| Consultas con tiempo registrado | 15 |
| Tiempo total de ejecución | 22,522 s |
| Tiempo acumulado n8n | 69,031 s |
| Tiempo acumulado de validación Python | 0,000189 s |
| Tiempo promedio por consulta | 4,603 s |

**Observaciones:**

- Las quince consultas fueron procesadas.
- No se registraron errores técnicos.
- Se obtuvieron diez consultas resueltas y cinco derivadas a revisión humana.
- Se detectó que `consulta_011` fue clasificada como `resolved`, aunque la respuesta no tenía evidencia suficiente para afirmar que no habría cursos presenciales en enero de 2027.
- La ejecución incluyó `consulta_017` y no `consulta_015`.

### 9.3. Prueba reciente: workflow de seis etapas

Se ejecutaron quince consultas utilizando:

- Un único Webhook.
- Seis trabajadores simultáneos.
- Workflow de seis etapas.
- Base de conocimiento cargada desde Python.

**Resultados obtenidos:**

| Métrica | Resultado |
|---|---:|
| Consultas encontradas | 15 |
| Consultas omitidas | 0 |
| Consultas procesadas | 15 |
| `resolved` | 10 |
| `needs_review` | 4 |
| `error` | 1 |
| Porcentaje de resolución | 66,67 % |
| Porcentaje de derivación | 26,67 % |
| Porcentaje de errores | 6,67 % |
| Trabajadores simultáneos | 6 |
| Webhooks | 1 |
| Consultas con tiempo registrado | 15 |
| Tiempo total de ejecución | 22,913 s |
| Tiempo acumulado n8n | 69,502 s |
| Tiempo acumulado de validación Python | 0,000195 s |
| Tiempo promedio por consulta | 4,634 s |

**Observaciones:**

- Las quince consultas fueron procesadas.
- Se obtuvieron diez consultas resueltas.
- Cuatro consultas fueron derivadas a revisión humana.
- Una consulta terminó con error HTTP 500: `consulta_015`.
- La respuesta de `consulta_011` volvió a presentar una clasificación que debe revisarse, porque la falta de información confirmada no permite afirmar una respuesta negativa.
- La consulta `consulta_013` presentó una clasificación de categoría que también requiere revisión.

### 9.4. Comparación entre los workflows de cuatro y seis etapas

| Métrica | Cuatro etapas | Seis etapas |
|---|---:|---:|
| Consultas procesadas | 15 | 15 |
| `resolved` | 10 | 10 |
| `needs_review` | 5 | 4 |
| `error` | 0 | 1 |
| Tiempo total | 22,522 s | 22,913 s |
| Tiempo acumulado n8n | 69,031 s | 69,502 s |
| Tiempo acumulado de validación Python | 0,000189 s | 0,000195 s |
| Tiempo promedio por consulta | 4,603 s | 4,634 s |

**Análisis:**

- El workflow de cuatro etapas finalizó 0,391 segundos antes que el de seis etapas.
- La diferencia de tiempo total fue aproximadamente del 1,74 % respecto de la ejecución de cuatro etapas.
- Ambas versiones obtuvieron diez consultas con estado `resolved`.
- La versión de cuatro etapas registró cinco consultas con `needs_review` y ningún error.
- La versión de seis etapas registró cuatro consultas con `needs_review` y un error HTTP 500.
- Los tiempos de validación en Python fueron muy pequeños en ambas ejecuciones.
- El tiempo acumulado de n8n corresponde a la suma de las duraciones individuales de las solicitudes. Debido al procesamiento paralelo, puede superar el tiempo total transcurrido de la ejecución.

**Limitación de la comparación:**

Aunque ambas ejecuciones procesaron quince consultas, los conjuntos no fueron exactamente iguales:

- La ejecución de cuatro etapas incluyó `consulta_017`.
- La ejecución de seis etapas incluyó `consulta_015`.

Por este motivo, los resultados no constituyen una comparación completamente equivalente. Para obtener una conclusión definitiva se debe repetir la prueba con los mismos quince archivos de entrada.

### 9.5. Configuración seleccionada

La configuración de cuatro etapas se mantiene como candidata para la arquitectura final por los siguientes motivos:

- Menor cantidad de nodos y menor complejidad del workflow.
- Tiempo total ligeramente inferior en la prueba realizada.
- Diez consultas resueltas, igual que en la versión de seis etapas.
- Ningún error técnico en esa ejecución.
- Integración sencilla con Python y un único Webhook.

La selección es provisional hasta repetir la comparación con el mismo conjunto de consultas y revisar las respuestas que no cumplieron los criterios funcionales.

### 9.6. Pendientes de validación del rendimiento

Para cerrar la comparación se debe:

1. Ejecutar las mismas quince consultas con el workflow de cuatro etapas.
2. Ejecutar las mismas quince consultas con el workflow de seis etapas.
3. Comprobar que los archivos de entrada sean idénticos.
4. Revisar especialmente la clasificación de `consulta_011`.
5. Revisar la categoría asignada a `consulta_013`.
6. Investigar el HTTP 500 de `consulta_015`.
7. Comparar los resultados funcionales y los tiempos de ambas versiones.
8. Conservar las capturas y los registros de las dos ejecuciones.

## 10. Criterios generales de aprobación

El sistema se considera correctamente probado cuando:

- Procesa consultas utilizando exclusivamente la base de conocimiento.
- Devuelve JSON válido con los seis campos obligatorios.
- Clasifica correctamente las consultas.
- Responde completamente las preguntas documentadas.
- Deriva a revisión humana las preguntas ambiguas, incompletas o sin evidencia.
- Deriva la consulta completa cuando una de sus partes no puede responderse.
- No inventa información ni interpreta la ausencia de datos como una respuesta negativa.
- Conserva correctamente los estados en `data/state.json`.
- Gestiona los errores técnicos sin perder la información previamente guardada.
- Procesa las consultas utilizando seis trabajadores simultáneos y un único Webhook.
- Muestra correctamente los resultados y las métricas en la terminal.
- Conserva evidencias de las ejecuciones realizadas.
- Permite comparar configuraciones utilizando el mismo conjunto de consultas.

**Resultado de la evaluación:** se comprobaron las funciones principales del sistema y se realizaron pruebas de rendimiento con dos versiones del workflow. Quedan pendientes la repetición de la comparación con entradas idénticas y la corrección de las clasificaciones observadas.

## 11. Ejecución de las pruebas

Desde la carpeta principal del proyecto se utilizaron los siguientes comandos.

**Verificar sintaxis de Python:**

```bash
python -m py_compile main.py processor.py utils.py http_client.py
```

**Verificar importación del procesador:**

```bash
python -c "from processor import procesar_consultas; print('Importación correcta')"
```

**Ejecutar el sistema:**

```bash
python main.py
```

**Comprobar los resultados:**

```text
data/state.json
```

**Verificar el estado de n8n:**

```bash
docker compose ps
```

**Consultar los registros de n8n:**

```bash
docker compose logs --tail=60 n8n
```

La dirección configurada en `config.json` debe coincidir exactamente con el Path del Webhook activo en n8n.

Configuración utilizada:

```json
{
  "webhook_url": "http://localhost:5678/webhook/consultas-optimizadas",
  "inbox_dir": "inbox",
  "state_file": "data/state.json"
}
```

La URL de producción requiere que el workflow esté publicado. Para utilizar la URL de prueba, el workflow debe estar en modo de escucha y debe utilizarse el endpoint de prueba correspondiente.

## 12. Evidencias

Se recopilaron evidencias de las pruebas realizadas, incluyendo:

## Evidencias del proyecto

Las siguientes capturas documentan la implementación, configuración y ejecución del sistema inteligente de gestión de consultas de Centro Horizonte.

1. Workflow principal de cuatro etapas

Se presenta el workflow principal de n8n, compuesto por cuatro etapas: Webhook, Edit Fields, Message a Model y Code.

![Workflow de cuatro etapas](../capturas/workflow%204%20etapas.png)

2. Workflow alternativo de seis etapas

Se presenta la configuración alternativa utilizada para comparar el funcionamiento y el rendimiento de ambas versiones.

![Workflow de seis etapas](../capturas/workflow%206%20etapas.png)

3. Configuración del modelo Gemini

Se muestra la configuración del nodo de Gemini utilizado para generar y clasificar las respuestas.

![Configuración de Gemini](../capturas/gemni.png)

4. Consulta respondida correctamente

Se presenta un ejemplo de consulta procesada satisfactoriamente, con estado `resolved`.

![Consulta respondida](../capturas/consulta%20respondida.png)

5. Consulta derivada a revisión humana

Se presenta un ejemplo de consulta que no puede responderse con la información disponible y que se deriva mediante el estado `needs_review`.

![Consulta derivada](../capturas/consulta%20derivada.png)

6. Consulta múltiple con información faltante

Se presenta una consulta con varias preguntas, donde al menos una parte no dispone de información suficiente. El sistema debe derivar la consulta completa a revisión humana.

![Consulta múltiple](../capturas/consulta%20m%C3%BAltiple.png)

7. Persistencia de resultados en JSON

Se muestra el archivo `data/state.json`, donde Python almacena los resultados y estados de las consultas procesadas.

![Archivo JSON](../capturas/data%20json.png)

8. Resultados de la ejecución en terminal

Se presenta el resumen de ejecución de Python, con las cantidades de consultas procesadas, resueltas, derivadas a revisión humana, errores y tiempos de procesamiento.

![Resultados en terminal](../capturas/resultado%20final%20en%20terminal.png)

9. Configuración de seis trabajadores simultáneos

Se muestra la configuración de concurrencia utilizada por Python para procesar hasta seis consultas simultáneamente.

![Seis trabajadores simultáneos](../capturas/seis%20trabajadores%20simult%C3%A1neos.png)
Las evidencias permiten documentar las comprobaciones realizadas y comparar las dos versiones del workflow.

## 13. Estado actual de las pruebas

Se completaron pruebas funcionales, técnicas y de rendimiento del sistema inteligente de gestión de consultas.

Las ejecuciones recientes utilizaron quince consultas, un único Webhook y seis trabajadores simultáneos en Python.

**Resultados del workflow de cuatro etapas:**

- 10 consultas `resolved`.
- 5 consultas `needs_review`.
- 0 consultas `error`.
- Tiempo total: 22,522 segundos.

**Resultados del workflow de seis etapas:**

- 10 consultas `resolved`.
- 4 consultas `needs_review`.
- 1 consulta `error`.
- Tiempo total: 22,913 segundos.

La versión de cuatro etapas presentó un tiempo ligeramente inferior y no registró errores técnicos en esa ejecución. Sin embargo, la comparación debe repetirse con los mismos quince archivos de entrada para confirmar la diferencia.

También se identificaron aspectos funcionales que requieren revisión, especialmente la consulta sobre cursos presenciales de enero de 2027, cuya falta de información confirmada no debe convertirse en una respuesta negativa. Se debe revisar además la categoría de una consulta incompleta y el error HTTP 500 registrado en la ejecución de seis etapas.

**Conclusión:** las principales funciones del sistema fueron ejecutadas y comprobadas. Se dispone de resultados funcionales y métricas de rendimiento para dos configuraciones del workflow. La versión de cuatro etapas es la candidata para continuar la validación, pero el cierre definitivo de las pruebas comparativas queda pendiente de repetir las ejecuciones con el mismo conjunto de consultas y corregir los casos detectados.

---

**Documento:** `docs/pruebas.md`  
**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte.  
**Tecnologías:** Python, n8n y Gemini.  
**Estado:** pruebas funcionales, técnicas y de rendimiento realizadas.