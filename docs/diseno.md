# Diseño de la solución

El proyecto consiste en desarrollar un prototipo de gestión de consultas para el Centro Horizonte, una institución educativa ficticia que recibe preguntas relacionadas con sus cursos, inscripciones, horarios, constancias y funcionamiento institucional.

## Problema y alcance

El sistema permitirá procesar consultas almacenadas en archivos de texto, utilizando la documentación institucional como fuente de información y un modelo de inteligencia artificial para analizar cada pregunta y determinar si puede responderse o si necesita revisión humana.

La solución estará compuesta por tres elementos principales: Python, n8n y Gemini.

El alcance del prototipo comprende:
- Lectura de consultas desde archivos .txt.
- Consulta de la documentación institucional disponible.
- Análisis y clasificación de las preguntas mediante inteligencia artificial.
- Generación de respuestas respaldadas por información documental.
- Derivación de consultas ambiguas, incompletas o que requieran intervención humana.
- Registro de resultados y conservación del estado de procesamiento mediante archivos JSON.
- Tratamiento de errores técnicos y posibilidad de reintentar consultas fallidas.

## Recorrido de una consulta

El procesamiento comenzará cuando se ejecute el programa Python.

1. Python recorrerá los archivos .txt de la carpeta inbox/ y leerá su contenido.

2. Obtendrá el identificador de cada consulta a partir del nombre del archivo.

3. Consultará el archivo JSON de estado para determinar si la consulta ya fue procesada.

4. Si su estado es resolved o needs_review, no volverá a enviarla.

5. Si es una consulta nueva o tiene estado error, Python enviará sus datos a n8n.

6. n8n recibirá la consulta y leerá la base de conocimiento institucional.

7. Gemini analizará la consulta considerando exclusivamente la información documental proporcionada.

8. n8n devolverá a Python un JSON con el identificador, la categoría, el estado, la respuesta o el motivo de derivación y las fuentes utilizadas.

9. Python validará la estructura y el contenido de la respuesta recibida.

10. Finalmente, actualizará el diccionario de resultados y lo guardará en un archivo JSON para conservar el estado entre ejecuciones.

## Decisiones

Durante el diseño se tomaron decisiones para asegurar que el sistema procese las consultas de forma ordenada, genere respuestas confiables y pueda gestionar los errores.
Política de estados
Se decidió utilizar tres estados:
•	resolved: indica que la consulta pudo responderse completamente utilizando información explícita de la base de conocimiento.
•	needs_review: indica que la consulta es ambigua, falta información, está fuera del alcance o requiere intervención humana.
•	error: indica que ocurrió un problema técnico durante el procesamiento, por ejemplo, un fallo de comunicación con n8n.
Se eligió esta separación para distinguir los problemas relacionados con el contenido de una consulta de los problemas técnicos del sistema. Los estados resolved y needs_review serán determinados por el análisis realizado mediante Gemini y n8n, mientras que Python gestionará los errores técnicos.
# Clasificación
Cada consulta tendrá una categoría para identificar el tema al que pertenece.
Las categorías serán: institución, cursos, inscripciones, horarios, calendario, certificaciones y fuera_de_alcance.
Se decidió utilizar categorías específicas porque permiten organizar las consultas y facilitar su análisis. Si una consulta no corresponde a los temas institucionales, podrá clasificarse como fuera_de_alcance.


## Fundamentación

Se decidió que las respuestas deberán basarse exclusivamente en la información disponible en la base de conocimiento.
Cada respuesta resuelta deberá incluir las fuentes utilizadas para respaldar la información. Si no existe información suficiente para responder, el sistema deberá derivar la consulta a revisión humana.
En las consultas que contienen varias preguntas, si alguna parte no puede resolverse, se derivará la consulta completa. De esta manera se evita entregar respuestas parciales o incompletas.
# Uso responsable de la inteligencia artificial
Se decidió utilizar la inteligencia artificial como una herramienta de apoyo para el análisis, la clasificación y la generación de respuestas a las consultas, estableciendo límites claros sobre su funcionamiento y alcance.
Gemini deberá generar respuestas basándose exclusivamente en la información disponible en la base de conocimiento, evitando inventar datos, realizar suposiciones o proporcionar información que no pueda ser respaldada por una fuente.
Para garantizar un uso responsable de la inteligencia artificial, se establecieron los siguientes criterios:
• Confiabilidad: las respuestas deberán estar respaldadas por información verificable de la base de conocimiento.
• Transparencia: se deberán identificar las fuentes utilizadas para generar cada respuesta resuelta.
• Supervisión humana: cuando exista información insuficiente, ambigüedad o incertidumbre, la consulta deberá derivarse a revisión humana.
• Privacidad y seguridad: se evitará enviar, almacenar o exponer datos personales o sensibles que no sean necesarios para el procesamiento de las consultas.
• Imparcialidad: se buscará generar respuestas objetivas, evitando prejuicios, discriminación y opiniones personales.
• Limitación del alcance: la inteligencia artificial deberá responder únicamente consultas relacionadas con los temas institucionales definidos en el proyecto.
Responsabilidad: el equipo será responsable de revisar el funcionamiento del sistema, detectar posibles respuestas incorrectas y realizar las correcciones necesarias.
Se reconoce que la inteligencia artificial puede cometer errores, interpretar incorrectamente una consulta o generar información que parezca correcta sin serlo. Por este motivo, no se considerará a Gemini como una fuente de información independiente, sino como una herramienta para interpretar y organizar la información disponible.
El objetivo es aprovechar las ventajas de la inteligencia artificial sin sustituir completamente el criterio humano, promoviendo un sistema confiable, transparente, seguro y responsable.
# Persistencia
Se decidió utilizar un archivo JSON para almacenar los resultados de las consultas, organizados mediante un identificador único.
Esta alternativa permite conservar la información entre ejecuciones y evitar que las consultas ya procesadas vuelvan a enviarse innecesariamente.
Las consultas con estado resolved o needs_review no se procesarán nuevamente. Las consultas con estado error podrán reintentarse en una ejecución posterior.
Si el archivo JSON está corrupto, Python deberá informar el problema y evitar sobrescribirlo silenciosamente.
Tratamiento de errores
Los errores técnicos serán gestionados por Python y se diferenciarán de las consultas que necesitan revisión humana.
Por ejemplo, si n8n no responde o se produce un problema de comunicación, Python registrará el identificador de la consulta y el motivo del error.
Se decidió no realizar reintentos ilimitados dentro de una misma ejecución. Los errores podrán intentarse nuevamente en una ejecución posterior, conservando los resultados anteriores.
# Alternativas consideradas
Aspecto	Decisión elegida	Alternativa considerada
Persistencia	Archivo JSON local para guardar los resultados de las consultas.	Base de datos externa, que requiere configuración y administración adicional.
Comunicación	HTTP mediante Webhook de n8n.	Comunicación directa entre Python y Gemini.
Análisis	Gemini coordinado mediante n8n.	Clasificación mediante reglas programadas en Python.
Consultas parcialmente resolubles	Derivar la consulta completa a revisión humana.	Responder solamente la parte que se puede resolver.
Errores técnicos	Registrar el error y permitir un nuevo intento en una ejecución posterior.	Reintentar continuamente hasta obtener una respuesta.

## Organización del trabajo

El equipo está integrado por tres personas. Se propone distribuir las responsabilidades de acuerdo con los principales componentes del sistema.
Distribución de responsabilidades
Las responsabilidades específicas se distribuirán entre los tres integrantes de acuerdo con las tareas que requiera el proyecto, teniendo en cuenta las fortalezas, los conocimientos y las dificultades de cada uno. La distribución será flexible y podrá modificarse durante el desarrollo para favorecer la colaboración y el aprendizaje de todo el equipo.
Actividades del equipo
Las actividades se organizarán en las siguientes etapas:
1.	Preparación: creación del repositorio, revisión del proyecto inicial y análisis de los requisitos.
2.	Diseño: definición de la arquitectura, recorrido de los datos, responsabilidades y política de estados.
3.	Desarrollo: implementación del procesamiento en Python, configuración del flujo de n8n e integración con Gemini.
4.	Pruebas: ejecución de las consultas de ejemplo, validación de respuestas y revisión de errores.
5.	Mejoras: corrección de problemas, ajustes en las instrucciones de Gemini y actualización de la documentación.
# Revisión y colaboración
Se realizarán revisiones para comprobar:
•	Que Python, n8n y Gemini se comuniquen correctamente.
•	Que las respuestas respeten el formato JSON establecido.
•	Que las categorías y los estados sean correctos.
•	Que las respuestas estén respaldadas por fuentes de la base de conocimiento.
•	Que los errores técnicos se registren correctamente.
•	Que los resultados de las pruebas coincidan con lo esperado.
•   Que la inteligencia artificial no genere información inventada o sin respaldo.
•   Que las consultas ambiguas o con información insuficiente se deriven correctamente a revisión humana.
•   Que se respete la privacidad y la seguridad de la información procesada.
•   Que las respuestas sean objetivas y no contengan contenido discriminatorio.

Que la inteligencia artificial respete los límites y las instrucciones establecidos por el equipo.
Los cambios importantes, las dificultades encontradas y las decisiones del equipo se registrarán en docs/bitacora.md.
La distribución de tareas podrá modificarse según los avances y las necesidades que aparezcan durante el desarrollo.

