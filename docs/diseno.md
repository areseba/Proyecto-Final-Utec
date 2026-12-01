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

Justifiquen estado, clasificación, fundamentación, persistencia y errores. Registren alternativas consideradas.

## Organización del trabajo

Relacionen actividades, responsabilidades y revisión entre integrantes.
