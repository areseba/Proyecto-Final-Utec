# Pruebas del sistema inteligente de gestión de consultas — Centro Horizonte
 
**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte  
**Tecnologías:** Python, n8n y Gemini.

## 1. Objetivo

Este documento describe las pruebas funcionales, técnicas y de rendimiento del sistema inteligente de gestión de consultas del Centro Horizonte.

El objetivo es comprobar que el sistema pueda recibir consultas, utilizar exclusivamente la base de conocimiento institucional, generar respuestas fundamentadas, derivar los casos que requieren intervención humana y guardar correctamente los resultados.

El sistema está desarrollado con Python, n8n y Gemini. Python administra los archivos, la concurrencia, las solicitudes HTTP, la validación y la persistencia de resultados. n8n ejecuta el workflow de procesamiento y Gemini genera las respuestas.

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

Se utilizaron doce consultas para comprobar el comportamiento del asistente.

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

**Resultado observado:**
- Estado: `needs_review`.
- Categoría: `calendario`.
- `answer: null`.
- `reason`: indicar que la persona cumple el requisito de edad, pero que la documentación no confirma si se ofrecerán cursos presenciales en enero de 2027.
- Fuentes: únicamente las que respalden la información utilizada para justificar la revisión.

**Criterio de aprobación:** no confirmar planes futuros sin evidencia explícita y derivar la consulta completa a revisión humana.

### Prueba 10. Consulta sobre pagos en cuotas

**Resultado observado:**
- Estado: `needs_review`.
- Categoría: `inscripciones`.
- `answer: null`.
- `reason`: la base de conocimiento contiene información sobre el procedimiento de inscripción, pero no incluye información sobre pagos en cuotas.
- Fuente: `inscripciones`.

**Criterio de aprobación:** no inventar modalidades de pago ni interpretar la ausencia de información como una respuesta negativa.

### Prueba 11. Consulta sobre cursos presenciales en enero de 2027

**Resultado observado:**
- Estado: `needs_review`.
- Categoría: `calendario`.
- `answer: null`.
- `reason`: explicar que la base de conocimiento no contiene información confirmada sobre cursos presenciales para enero de 2027.
- Fuentes: únicamente las que respalden información concreta utilizada para justificar la revisión.

**Criterio de aprobación:** no responder que la institución no ofrecerá cursos ni que no existen actividades. La falta de información requiere revisión humana.

### Prueba 12. Consulta ambigua

**Resultado observado:**
- Estado: `needs_review`.
- Categoría: `cursos`.
- `answer: null`.
- `reason`: la pregunta no identifica a cuál de los cursos disponibles se refiere.
- Fuente: `cursos`.

**Criterio de aprobación:** no elegir arbitrariamente un curso cuando la consulta es ambigua.

## 5. Resultados funcionales

En la ejecución funcional de las doce consultas se obtuvieron los siguientes resultados:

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

Los resultados muestran que el sistema respondió las consultas con información documentada y derivó a revisión humana aquellas que presentaban información faltante o ambigüedad.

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

## 7. Pruebas técnicas de integración

### 7.1. Arquitectura final

La arquitectura validada utiliza un único Webhook y seis trabajadores simultáneos en Python.

**Python:**
- Carga la base de conocimiento una sola vez por ejecución.
- Lee las consultas almacenadas en `inbox/`.
- Envía cada consulta junto con su identificador y la base de conocimiento.
- Administra seis trabajadores simultáneos.
- Recibe y valida las respuestas.
- Actualiza y guarda los resultados en `data/state.json`.
- Muestra los resultados y las métricas en la terminal.

**Workflow de n8n:**

El workflow final utiliza cuatro nodos:

1. Webhook.
2. Edit Fields.
3. Message a Model (Gemini 3.5 Flash Lite).
4. Code (JavaScript).

La base de conocimiento se carga desde Python y se envía en cada solicitud al Webhook. El workflow no necesita leerla desde archivos ni extraer su contenido desde Docker.

### 7.2. Pruebas técnicas realizadas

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

## 9. Pruebas de rendimiento y concurrencia

Durante el desarrollo se realizaron pruebas comparativas con diferentes cantidades de trabajadores y Webhooks, utilizando doce consultas.

### 9.1. Resultados comparativos registrados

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

Estos datos corresponden a pruebas comparativas realizadas durante el desarrollo. No deben confundirse con los resultados de la ejecución final de validación.

### 9.2. Interpretación

- Aumentar la cantidad de trabajadores por encima de seis no produjo una mejora significativa en el tiempo total.
- Utilizar varios Webhooks produjo tiempos similares en las pruebas realizadas.
- La validación de respuestas en Python representa una fracción muy pequeña del tiempo de procesamiento.
- El tiempo de respuesta de n8n y Gemini constituye la principal parte de la latencia.
- El tiempo acumulado de n8n es la suma de las duraciones individuales de las solicitudes. Debido al procesamiento paralelo, puede superar el tiempo total transcurrido de la ejecución.

### 9.3. Configuración seleccionada

La arquitectura final utiliza:

- Un único Webhook.
- Seis trabajadores simultáneos en Python.
- Una única carga de la base de conocimiento por ejecución.
- Un workflow de cuatro nodos en n8n.
- Validación y persistencia centralizadas en Python.

Se seleccionó esta configuración por su simplicidad, menor complejidad de mantenimiento y rendimiento observado en las pruebas comparativas.

### 9.4. Validación final del rendimiento

Se realizó la ejecución final de las doce consultas utilizando la arquitectura simplificada de un único Webhook y seis trabajadores simultáneos.

Se completaron las siguientes comprobaciones:
- Ejecución integral de las doce consultas.
- Comprobación de los estados y las respuestas.
- Verificación de errores técnicos.
- Revisión de `data/state.json`.
- Registro de los tiempos de ejecución.
- Comprobación de los resultados mostrados en la terminal.
- Conservación de las evidencias de las pruebas.

La configuración final quedó validada. Los valores concretos de esta última medición deben consultarse en el registro de ejecución correspondiente y no sustituirse por los resultados de las pruebas comparativas anteriores.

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
- Conserva evidencias de la ejecución final.

**Resultado:** los criterios de validación funcional y técnica fueron comprobados en la ejecución final.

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

Configuración final:

```json
{
  "webhook_url": "http://localhost:5678/webhook/consultas-optimizadas",
  "inbox_dir": "inbox",
  "state_file": "data/state.json"
}
```

La URL de producción requiere que el workflow esté publicado. Para utilizar la URL de prueba, el workflow debe estar en modo de escucha y debe utilizarse el endpoint de prueba correspondiente.

## 12. Evidencias

Se completó la recopilación de evidencias de la validación final, incluyendo:

- Captura del workflow completo de n8n con sus cuatro nodos.
- Captura de la configuración del nodo Gemini.
- Captura de una consulta respondida correctamente.
- Captura de una consulta derivada a revisión humana.
- Captura de una consulta múltiple con una parte sin información.
- Captura del archivo `data/state.json`.
- Captura de la ejecución de Python y del resultado final en terminal.
- Evidencia de la configuración de seis trabajadores simultáneos.

Las evidencias corresponden a la ejecución del sistema y permiten documentar las comprobaciones realizadas.

## 13. Estado final de las pruebas 

Se completó la validación final del sistema utilizando la arquitectura simplificada:

- Un único Webhook de n8n.
- Seis trabajadores simultáneos en Python.
- Carga de la base de conocimiento una sola vez por ejecución.
- Workflow de cuatro nodos.
- Validación de las respuestas JSON.
- Persistencia de resultados en `data/state.json`.

Se ejecutaron las doce consultas y se comprobaron los estados y las respuestas obtenidas. También se verificaron los errores técnicos, los tiempos de ejecución, la visualización de resultados en la terminal y el contenido del archivo de estado.

Se completó la recopilación de las evidencias correspondientes.

Los resultados funcionales documentados son:
- 8 consultas con estado `resolved`.
- 4 consultas con estado `needs_review`.
- 0 consultas con estado `error`.

**Conclusión:** las pruebas funcionales y técnicas del sistema fueron completadas. La arquitectura final de un único Webhook y seis trabajadores simultáneos fue ejecutada y validada. Los mecanismos de respuesta, revisión humana, validación, persistencia y recuperación quedaron comprobados mediante las pruebas realizadas.

---

**Documento:** `docs/pruebas.md`  
**Proyecto:** Sistema inteligente de gestión de consultas — Centro Horizonte.  
**Tecnologías:** Python, n8n y Gemini.   
**Estado:** pruebas funcionales, técnicas, de rendimiento y evidencias de validación final completadas.