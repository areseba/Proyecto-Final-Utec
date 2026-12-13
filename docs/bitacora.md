# Bitácora del equipo

## Integrantes y acuerdos

Integrantes

- Daniel Gallo
- Sebastián Arellano
- Pedro Leites

## Organización y responsabilidades

Las responsabilidades específicas se distribuirán entre los tres integrantes de acuerdo con las tareas que requiera el proyecto, teniendo en cuenta las fortalezas, los conocimientos y las dificultades de cada uno.
La distribución será flexible y podrá modificarse durante el desarrollo para favorecer la colaboración y el aprendizaje de todo el equipo.
Las principales áreas de trabajo serán Python, n8n, Gemini, las pruebas y la documentación.

## Comunicación y revisión entre pares

Se establecieron WhatsApp y Google Meet como canales de comunicación del equipo.
WhatsApp se utilizará para mantener el contacto diario, compartir avances y coordinar tareas. Google Meet se utilizará para realizar reuniones diarias a las 18 hs, para analizar el proyecto y tomar decisiones en conjunto.
Los integrantes revisarán el trabajo de los demás para detectar errores, proponer mejoras y comprobar que las decisiones cumplan con los requisitos del proyecto.

## Registro de trabajo

### Sesión 1

- Fecha y participantes: 01/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Preparar el espacio de trabajo y comenzar a comprender la estructura y el funcionamiento del proyecto.

- Cambios realizados y evidencia asociada:

    - Se creó el repositorio del proyecto en GitHub.
    - Se descargó el proyecto inicial en formato ZIP.
    - Se extrajeron y cargaron los archivos al repositorio.
    - Se comenzó a elaborar el documento docs/diseno.md.
    - Se analizó el flujo general del proyecto y la conexión entre Python, n8n y Gemini.
    - Se establecieron WhatsApp y Google Meet como canales de comunicación.

- Decisiones y motivos: Se decidió utilizar el repositorio de GitHub para compartir los archivos y mantener organizado el trabajo. También se definieron canales de comunicación para facilitar la coordinación.

- Dificultades y cómo se investigaron: Fue necesario comprender la estructura inicial del proyecto y cómo se relacionan sus diferentes componentes. Para ello se revisaron los documentos y las instrucciones proporcionadas.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA para ordenar las ideas, redactar y revisar los documentos. El equipo comprobo que el contenido reflejo las decisiones tomadas.

- Material generado que se corrigió o descartó y motivo: Se revisaron las primeras propuestas de diseño y se ajustaron para que coincidieran con la arquitectura y los requisitos establecidos.

- Próximos pasos y responsables: Continuar con el documento de diseño, completar los apartados pendientes y definir la distribución de responsabilidades.

### Sesión 2

- Fecha y participantes: 02/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Finalizar el diseño de la solución y documentar el trabajo realizado por el equipo.

- Cambios realizados y evidencia asociada:

    - Se completó el documento docs/diseno.md.
    - Se describió el problema que busca resolver el prototipo y sus límites.
    - Se documentó el recorrido de una consulta y las responsabilidades de Python, n8n y Gemini.
    - Se registraron las decisiones sobre estados, clasificación, fundamentación, persistencia y errores.
    - Se incluyeron alternativas consideradas.
    - Se comenzó y completó el documento docs/bitacora.md.

- Decisiones y motivos: Se decidió mantener un archivo JSON para almacenar los resultados, diferenciar los estados resolved, needs_review y error, y distribuir las responsabilidades entre los integrantes según sus fortalezas y conocimientos.

- Dificultades y cómo se investigaron: Fue necesario organizar las decisiones técnicas y definir cómo documentarlas. Se revisaron los requisitos del proyecto y se utilizó la IA como apoyo para mejorar la redacción y la estructura de los documentos.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA para ordenar las ideas, redactar y revisar los documentos. El equipo debe comprobar que el contenido refleje las decisiones tomadas y que coincida con la especificación técnica.

- Material generado que se corrigió o descartó y motivo: Se modificó la propuesta inicial de distribución fija de tareas porque todavía no se habían definido las responsabilidades individuales. Se optó por una distribución flexible según las fortalezas y dificultades de cada integrante.

- Próximos pasos y responsables: Revisar los documentos entre los tres integrantes, definir la distribución de tareas y comenzar con la implementación de los componentes del sistema.

### Próximas actividades

- Revisar que los archivos del repositorio estén completos.
- Preparar el entorno de trabajo.
- Actualizar esta bitácora después de cada sesión importante.

### Sesión 3

- Fecha y participantes: 03/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Preparar y verificar el entorno local de desarrollo para comenzar a construir y probar el workflow del sistema.

- Cambios realizados y evidencia asociada:

    - Se verificó que Python es superior 3.11 y está instalado.
    - Se comprobó que Docker y Docker Compose están disponibles.
    - Se inició n8n utilizando el archivo compose.yaml del starter mediante el comando docker compose up -d.
    - Se comprobó que el contenedor de n8n se encuentra funcionando correctamente mediante docker compose ps.
    - Se creó la cuenta local de n8n y se accedió al editor de workflows.
    - Se configuró y guardó la credencial de Google Gemini en n8n.
    - Se seleccionó el modelo gemini-3.5-flash-lite.
    - Se verificó que el archivo knowledge_base.md está disponible y tiene permisos de lectura dentro del contenedor, en la ruta /files/knowledge/knowledge_base.md.

- Decisiones y motivos: Se decidió utilizar el entorno proporcionado por el starter, manteniendo Docker Compose para ejecutar n8n y utilizando la credencial de Gemini desde el propio workflow. Se verificó el acceso a la documentación institucional para asegurar que estará disponible durante el procesamiento de las consultas.

- Dificultades y cómo se investigaron: Surgieron dificultes en hardware por determinados recursos de algunos equipos, eso trajo demoras en determinadas ejecuciones como ser Docker con  n8n,  además tuvimos algunas dudas para encontrar las opciones de configuración de credenciales en n8n. Se resolvieron explorando el editor y seleccionando la acción correspondiente. También se utilizó el comando de Git Bash para comprobar que la documentación institucional estuviera disponible dentro del contenedor de n8n.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA revisar el documento generado. El equipo comprobó que el contenido reflejo las decisiones tomadas.

- Material generado que se corrigió o descartó y motivo: No fue necesario modificar el archivo compose.yaml ni realizar cambios en la configuración inicial del starter, ya que los servicios se iniciaron correctamente y la documentación quedó accesible.

- Próximos pasos y responsables: Comenzar el desarrollo del programa que leerá las consultas, las enviará a n8n y conservará sus resultados entre ejecuciones.

### Sesión 4

- Fecha y participantes: 04/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Comenzar la implementación del archivoprocesador Python, analizar su flujo de ejecución y comprender cómo se organizarán sus diferentes responsabilidades y componentes.

- Cambios realizados y evidencia asociada:

    - Se creó el archivo local config.json a partir de config.example.json, conservando los parámetros de configuración proporcionados por el starter.

    - Se comprobó que config.json está excluido del seguimiento de Git mediante las reglas establecidas en .gitignore, evitando publicar la configuración local en GitHub.

    - Se investigó el flujo de ejecución que deberá seguir el procesador (processor.py), desde la lectura de las consultas hasta el envío a n8n y la persistencia de los resultados.

    - Se analizó la estructura de los archivos JSON y la forma de importarlos y leerlos desde Python utilizando el módulo json.

    - Se comenzó a desarrollar una primera versión de processor.py, incorporando los imports necesarios para trabajar con JSON, rutas y manejo de errores, además de la importación de la función call_n8n y la excepción WebhookError proporcionadas en http_client.py.

    - Se definieron conjuntos de valores permitidos para las categorías y las fuentes de las respuestas, así como los campos obligatorios que deberá contener el JSON devuelto por n8n.

    - Se implementó una primera función auxiliar, cargar_json(), encargada de abrir un archivo con codificación UTF-8 y devolver su contenido mediante json.load().

- Decisiones y motivos: Se decidió mantener config.json como archivo de configuración local, sin incorporarlo al repositorio público. También se comenzó a organizar el procesador teniendo en cuenta el contrato establecido en la especificación técnica, definiendo desde el inicio las categorías, las fuentes y los campos que deberán validarse. Se tomó como referencia la documentación y las instrucciones compartidas por los profesores para orientar la implementación.

- Dificultades y cómo se investigaron: Fue necesario comprender cómo organizar el flujo de ejecución y cómo interactúan los distintos componentes del programa. También se investigó el funcionamiento de la importación de módulos, la lectura de archivos JSON y el uso de rutas mediante pathlib. Para resolver estas dudas se revisó el código proporcionado en el starter, la documentación técnica y los ejemplos disponibles.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA como apoyo para comprender el flujo del programa, analizar la organización del código y aclarar conceptos relacionados con la lectura de JSON y la utilización de módulos de Python. También se tomó como referencia la documentación compartida por los profesores. El equipo revisó las propuestas y las contrastó con la especificación técnica y los archivos existentes del proyecto.

- Material generado que se corrigió o descartó y motivo: Se analizaron distintas alternativas para organizar el código del archivo processor.py. Se consideró una estructura concentrada en un único archivo y otra con módulos separados por responsabilidad. Se tomó como referencia una propuesta de arquitectura modular para orientar el desarrollo y facilitar la comprensión, el mantenimiento y las pruebas de los componentes. La implementación actual corresponde a una primera versión y continuará evolucionando.

- Próximos pasos y responsables: Continuar con el desarrollo del procesador en Python (separando las responsabilidades en diferentes archivos), completar las funciones de lectura de configuración y consultas, implementar la carga y persistencia de estados y desarrollar la validación de las respuestas recibidas desde n8n. Luego se integrarán los componentes y se realizarán pruebas de funcionamiento.

### Sesión 5

- Fecha y participantes: 05/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Continuar con la implementación del procesador Python, desarrollando las funciones necesarias para guardar los estados de las consultas, validar las respuestas recibidas desde n8n y registrar los errores.

- Cambios realizados y evidencia asociada:

    - Se implementó la función guardar_estado(), encargada de almacenar el diccionario de estados en un archivo JSON mediante un archivo temporal.

    - Se implementó la función validar_respuesta(), encargada de comprobar los campos obligatorios, los tipos de datos, el identificador, las categorías, los estados, las fuentes y la coherencia de las respuestas recibidas desde n8n.

    - Se implementó la función registrar_error(), encargada de registrar el estado error y su motivo en el diccionario de estados, permitiendo identificar las consultas que deberán volver a procesarse.

    - Se realizaron comprobaciones de sintaxis y pruebas individuales de las funciones del procesador.

- Decisiones y motivos: Se decidió utilizar un archivo temporal para reducir el riesgo de pérdida o corrupción de los resultados durante la escritura. También se decidió validar las respuestas antes de almacenarlas y diferenciar los errores técnicos o de validación de los estados resolved y needs_review. Se optó por trabajar en una rama independiente para facilitar la revisión entre pares mediante un Pull Request.

- Dificultades y cómo se investigaron: Durante la implementación se detectó un error de sintaxis. Se utilizó el comando python -m py_compile processor.py para identificar el problema y se revisó el código para corregirlo. También se realizaron pruebas individuales para comprender el comportamiento de las funciones ante diferentes situaciones.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA como apoyo para comprender el código, analizar el funcionamiento de las funciones, identificar errores y preparar las pruebas. Se realizaron comprobaciones mediante Python para verificar el comportamiento del código. Se tuvo en cuenta que la validación de la estructura de las respuestas no garantiza por sí sola la veracidad de la información generada por Gemini.

- Material generado que se corrigió o descartó y motivo: Se corrigieron errores de sintaxis y se incorporaron comprobaciones adicionales de los tipos de datos de las categorías y los estados para evitar errores inesperados durante la validación de las respuestas.

- Próximos pasos y responsables: Continuar con el desarrollo del archivo processor.py, implementando la lectura de la configuración y de las consultas almacenadas en la carpeta inbox, así como la carga de los estados guardados en ejecuciones anteriores. Integrar las funciones desarrolladas con call_n8n(), establecer el flujo principal de procesamiento de las consultas y definir la lógica de reintento para aquellas que se encuentren en estado error.

### Sesión 6

- Fecha y participantes: 06/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Continuar con la implementación del procesador Python, integrando las funciones desarrolladas anteriormente y completando el flujo principal para procesar las consultas almacenadas en la carpeta `inbox`.

- Cambios realizados y evidencia asociada:
    - Se implementó la función `procesar_consultas()`, encargada de coordinar el funcionamiento general del procesador.
    - Se incorporó la lectura y validación del archivo `config.json`, comprobando la existencia de las claves necesarias y que sus valores tengan los tipos y contenidos esperados.
    - Se agregaron comprobaciones para detectar la ausencia de archivos necesarios, como `http_client.py` y `knowledge/knowledge_base.md`.
    - Se implementó la carga de los estados guardados en `data/state.json`, contemplando errores de lectura y archivos JSON inválidos, sin sobrescribir el archivo original.
    - Se incorporó la búsqueda de archivos `.txt` en la carpeta `inbox` y el tratamiento del caso en que no existan consultas para procesar.
    - Se integró `call_n8n()` para enviar las consultas al Webhook y `validar_respuesta()` para comprobar las respuestas recibidas.
    - Se incorporó la lógica para omitir las consultas que ya se encuentran en estado `resolved` o `needs_review`, y permitir volver a procesar aquellas registradas con estado `error`.
    - Se integró `registrar_error()` para guardar los errores técnicos o de validación y se mantuvo el guardado de resultados mediante `guardar_estado()`.
    - Se agregó el bloque principal de ejecución para que el procesador pueda iniciarse mediante el comando `python processor.py`.
    - Se realizaron comprobaciones con `python -m py_compile processor.py` y una prueba de importación del módulo.

- Decisiones y motivos: Se decidió centralizar el flujo de procesamiento en `procesar_consultas()` para integrar las funciones existentes y facilitar la ejecución del programa. También se incorporaron comprobaciones preventivas para detectar archivos o configuraciones faltantes y evitar que el programa continúe cuando no dispone de los elementos necesarios. Se mantuvo la política de estados para evitar procesar nuevamente consultas ya resueltas y permitir reintentos de las que presentaron errores.

- Dificultades y cómo se investigaron: Al ejecutar el procesador con las consultas disponibles en `inbox`, se obtuvo un error HTTP 404 para todas ellas. Se identificó que el problema se debe a que el Webhook configurado en `http://127.0.0.1:5678/webhook/consultas` todavía no está creado o activado en n8n. A pesar de este inconveniente, se comprobó que Python ejecuta el flujo, detecta los errores y guarda sus motivos en `data/state.json`.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA como apoyo para integrar las funciones, revisar el tratamiento de errores, comprender la lógica de procesamiento y mejorar las comprobaciones del programa. Las sugerencias se verificaron mediante pruebas de sintaxis, importación y ejecución del procesador. Se comprobó que el error HTTP 404 corresponde a la ausencia del Webhook y no a un error de sintaxis de Python.

- Material generado que se corrigió o descartó y motivo: Se revisó y amplió el archivo `processor.py`, incorporando el flujo principal de ejecución y controles adicionales para archivos y configuraciones faltantes. Se corrigieron detalles de implementación para que los errores puedan registrarse sin interrumpir innecesariamente el procesamiento de las demás consultas.

- Próximos pasos y responsables: Continuar con la creación y configuración del workflow de n8n, incluyendo el Webhook de recepción de consultas, el acceso a la base documental y la integración con Gemini. Posteriormente, probar la comunicación completa entre Python y n8n, verificar las respuestas generadas y comprobar el funcionamiento de los estados `resolved`, `needs_review` y `error`. El equipo continuará con la integración y revisión conjunta del proyecto.

### Sesión 7

- Fecha y participantes: 07/12/2026. Daniel Gallo participo por WhatsApp ya que se le complico participar online, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Continuar con la implementación del workflow de n8n, completar la integración de sus nodos y comprobar la comunicación entre el Webhook, la base de conocimiento y el modelo Gemini.

- Cambios realizados y evidencia asociada:

    - Se completó la configuración del nodo Webhook para recibir consultas mediante el método POST, utilizando la ruta consultas.
    - Se configuró el Webhook para responder cuando finaliza el último nodo del workflow, devolviendo el primer elemento en formato JSON.
    - Se completó la conexión de los nodos del workflow: Webhook, Read/Write Files from Disk, Extract From File, Edit Fields, Google Gemini y Code.
    - Se verificó el acceso de n8n al archivo knowledge/knowledge_base.md dentro del contenedor Docker, comprobando su existencia en /files/knowledge/knowledge_base.md.
    - Se comprobó individualmente el funcionamiento de la lectura del archivo, la extracción de su contenido y la preparación de los campos de entrada.
    - Se verificó que Gemini recibe la pregunta y la base de conocimiento, y genera una respuesta estructurada con los campos id, category, status, answer, reason y sources.
    - Se completó la configuración del nodo Code para convertir la respuesta de Gemini en un objeto JSON con los seis campos requeridos por el procesador Python.
    - Se realizó una prueba de integración completa mediante el Webhook de prueba (/webhook-test/consultas), enviando una consulta con identificador prueba3.
    - Se comprobó que el workflow ejecuta correctamente todos sus nodos y devuelve una respuesta JSON válida, con estado resolved y la fuente institucion.

- Decisiones y motivos: Se decidió mantener la lectura de la base de conocimiento dentro del contenedor Docker mediante la ruta /files/knowledge/knowledge_base.md. También se mantuvo la configuración del Webhook para responder al finalizar el último nodo, evitando incorporar un nodo adicional de respuesta. Se verificó cada etapa individualmente antes de realizar la prueba completa, para facilitar la identificación de posibles errores.

- Dificultades y cómo se investigaron: Durante las pruebas se observó que inicialmente el Webhook devolvía únicamente los datos originales recibidos y los demás nodos no mostraban ejecución. Se investigó el funcionamiento de cada nodo por separado y se comprobó que todos procesaban correctamente la información. Posteriormente, se realizó una nueva prueba desde el Webhook y se consiguió ejecutar el flujo completo. 

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA como apoyo para configurar los nodos de n8n, comprender el funcionamiento del Webhook, revisar las expresiones y comprobar el formato de los datos intercambiados. Las sugerencias se verificaron mediante ejecuciones individuales de los nodos y una prueba completa con curl, comprobando que la respuesta obtenida coincidiera con los seis campos definidos para el contrato entre n8n y Python.

- Material generado que se corrigió o descartó y motivo: Se revisó la configuración de los nodos de lectura, extracción, edición de campos, Gemini y Code. También se verificó la ruta de acceso a la base documental dentro de Docker. No fue necesario modificar el archivo de conocimiento ni la estructura principal del proyecto.

- Próximos pasos y responsables: Activar o publicar el workflow de n8n y comprobar el funcionamiento del Webhook de producción (http://127.0.0.1:5678/webhook/consultas). Posteriormente, realizar la integración con processor.py, ejecutar las consultas almacenadas en inbox y verificar el registro de los estados resolved, needs_review y error. El equipo continuará con las pruebas de integración y la revisión general del sistema.

### Sesión 8

- Fecha y participantes: 08/12/2026. Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Propósito de la sesión: Completar la integración entre el procesador Python y el workflow de n8n, optimizar el tiempo de procesamiento de las consultas y mejorar el prompt utilizado por Gemini para obtener respuestas más precisas y una clasificación coherente con los criterios establecidos en el proyecto.

- Cambios realizados y evidencia asociada:

    - Se corrigió la conexión entre Python y n8n mediante la publicación del workflow. Se identificó que se estaba utilizando una URL de prueba (/webhook-test/consultas) en las comprobaciones realizadas desde la terminal con el comando curl, mientras que el archivo config.json debía utilizar la URL del Webhook de producción.

    - Se actualizó la configuración de config.json con la dirección http://localhost:5678/webhook/consultas, utilizando el método HTTP POST.

    - Se comprobó que el procesador Python puede comunicarse correctamente con n8n y ejecutar las consultas almacenadas en la carpeta inbox.

    - Se verificó que los resultados de las consultas se almacenan correctamente en el archivo data/state.json, incluyendo las respuestas generadas y sus respectivos estados.

    - Se publicó el workflow de n8n y se exportó su configuración en formato JSON, incorporando el archivo workflow.json a la carpeta del proyecto para conservar una copia de la implementación.

    - Se optimizó la función procesar_consultas() para reducir el tiempo total de ejecución. La implementación original demoraba aproximadamente 2 minutos en procesar las 12 consultas, mientras que la nueva versión permite procesar tres consultas simultáneamente, reduciendo el tiempo total a aproximadamente entre 30 y 40 segundos.

    - Se incorporó la medición de tiempos mediante el módulo time de Python, agregando información sobre la duración individual del procesamiento de cada consulta y el tiempo total de ejecución.

    - Se revisó y mejoró el prompt utilizado por Gemini para reducir errores en la interpretación de la información de la base de conocimiento y mejorar la clasificación de las respuestas.

    - Se detectaron inconsistencias relacionadas con los plazos y horarios. En particular, en la consulta 2, Gemini interpretaba incorrectamente un intervalo comprendido entre las 19 y las 21 horas, generando respuestas que indicaban un horario de 19 a 19.

    - Se analizaron también las consultas 9 y 11, en las que se observaron diferencias en la clasificación de los resultados entre resolved y needs_review, dependiendo de la ejecución y del prompt utilizado.

    - Se consultó con el profesor/tutor Ignacio y se estableció como criterio que las consultas cuya información no se encuentre en la base de conocimiento deben clasificarse como needs_review.

- Decisiones y motivos: Se decidió utilizar el Webhook de producción para la comunicación entre Python y n8n, manteniendo la URL correspondiente en config.json. También se resolvió conservar una copia exportada del workflow en el repositorio para facilitar su respaldo y revisión. Se optó por procesar las consultas en grupos de tres simultáneamente, ya que las pruebas demostraron una reducción considerable del tiempo de ejecución. Además, se incorporó la medición de tiempos para disponer de información objetiva que permita evaluar futuras optimizaciones. En cuanto a la clasificación, se estableció que cuando una consulta no pueda responderse por falta de información en la base de conocimiento, su estado será needs_review, evitando marcar como resueltas consultas cuya respuesta no esté suficientemente fundamentada.

- Dificultades y cómo se investigaron: La principal dificultad inicial fue el error HTTP 404 que se obtenía al ejecutar el programa, debido a que se estaba utilizando una dirección de Webhook de prueba en lugar de la dirección de producción correspondiente al workflow publicado. Para identificar el problema se contó con la ayuda del profesor/tutor Javier, quien orientó al equipo en la comprobación de la URL, el método HTTP POST y el funcionamiento del Webhook. También se detectaron dificultades en las respuestas generadas por Gemini, principalmente en la interpretación de intervalos horarios y en la clasificación de determinadas consultas. Para investigar estos comportamientos se compararon los resultados obtenidos en diferentes ejecuciones y se revisaron las respuestas en relación con la información disponible en la base de conocimiento. Se consultó con el profesor/tutor Ignacio para definir un criterio uniforme de clasificación.

- Uso de IA o ayuda externa y cómo se verificó: Se utilizó la IA como apoyo para desarrollar y revisar la optimización del algoritmo de procesamiento concurrente, así como para analizar posibles mejoras en el prompt de Gemini. También se utilizó para comparar los diferentes resultados obtenidos en los archivos JSON y las respuestas generadas a partir de distintas versiones del prompt. Las propuestas se verificaron mediante ejecuciones del procesador, mediciones de tiempo y comparación de los resultados almacenados en data/state.json con la información de la base de conocimiento. Además, se contó con la orientación de los profesores/tutores Javier e Ignacio para resolver problemas de integración y establecer criterios de clasificación.

- Material generado que se corrigió o descartó y motivo: Se corrigió la configuración de la URL del Webhook en config.json, sustituyendo la dirección de prueba por la de producción. Se actualizó la implementación de procesar_consultas() para incorporar el procesamiento simultáneo de tres consultas y la medición de tiempos. También se realizaron distintas modificaciones y pruebas sobre el prompt de Gemini, descartando o ajustando formulaciones que no permitían interpretar correctamente los intervalos horarios o que producían inconsistencias en la clasificación de las consultas 9 y 11. Finalmente, se incorporó el archivo workflow.json con la configuración exportada del workflow publicado.

- Próximos pasos y responsables: Continuar mejorando el prompt de Gemini para garantizar que las consultas que no puedan responderse por falta de información en la base de conocimiento se clasifiquen como needs_review. También se deberá contemplar el caso de consultas que contengan varias preguntas, estableciendo que si alguna de ellas no puede responderse por falta de información, el resultado general sea needs_review. Se buscará que el prompt sea adaptable a diferentes bases de conocimiento y contextos, sin depender exclusivamente de la información de Centro Horizonte. Por otra parte, se continuará mejorando el workflow de n8n para evitar que la base de conocimiento se lea nuevamente por cada consulta, buscando que se cargue una sola vez y que su contenido pueda reutilizarse durante todo el procesamiento. El equipo trabajará conjuntamente en estos ajustes, realizando pruebas y comparando los resultados para verificar su funcionamiento.

### Sesión del 09/12/2026

- Proyecto: Sistema inteligente de gestión de consultas

- Equipo: Daniel Gallo, Sebastián Arellano y Pedro Leites.

- Objetivo de la sesión

Continuar con la integración y validación del sistema de gestión de consultas, mejorar las instrucciones de Gemini y comprobar que las respuestas respeten la información disponible en la base de conocimiento institucional.

- Actividades realizadas

Revisión del workflow de n8n
Se revisó el funcionamiento del workflow y la información enviada al nodo de Google Gemini.
Se comprobó que el modelo recibía los datos de la consulta individual:
    - Identificador de la consulta.
    - Pregunta del usuario.
    - Contenido de la base de conocimiento institucional.
Durante las pruebas se detectaron errores de ejecución en el nodo de Message model, incluyendo respuestas HTTP 400, HTTP 404 y HTTP 500.
Se revisó la configuración de los mensajes del nodo, identificándose una posible duplicación de instrucciones en el mensaje de sistema. Se analizaron ajustes para separar correctamente las instrucciones del contenido de la consulta.

- Mejora del prompt de Gemini

Se trabajó en una nueva versión del prompt para reforzar la precisión de las respuestas.
Se incorporaron reglas para:
    - Utilizar exclusivamente información presente en la base de conocimiento.
    - No inventar datos ni completar información mediante suposiciones.
    - Derivar a revisión humana las consultas que no tengan evidencia suficiente.
    - Identificar y analizar todas las preguntas cuando una consulta contiene varios interrogantes.
    - Derivar la consulta completa si alguna de sus partes no puede responderse.
    - Detectar preguntas ambiguas o incompletas.
    - Verificar requisitos y edades antes de responder.
    - No interpretar la ausencia de información como una respuesta negativa.
    - Mantener correctamente los horarios y sus intervalos completos.
    - Utilizar únicamente las categorías y fuentes permitidas.
    - Devolver exclusivamente un objeto JSON con la estructura definida por el proyecto.

- Optimización del procesamiento

Se analizó una alternativa para reducir el tiempo de ejecución del workflow: leer la base de conocimiento una sola vez y reutilizar su contenido para procesar varias consultas.
Se planteó evaluar el procesamiento por lotes de hasta tres consultas.
Esta optimización quedó como propuesta de mejora y no se considera una funcionalidad implementada en esta sesión.

- Pruebas funcionales

Se trabajó con las doce consultas de prueba incluidas en la carpeta inbox/.
Se verificó el comportamiento del sistema ante consultas que podían responderse con la documentación y ante casos que requerían revisión humana.
Los casos contemplaron preguntas sobre cursos, inscripciones, horarios, costos, certificaciones, información institucional y consultas con información faltante o ambigua.

- Resultados obtenidos
En la última ejecución funcional de las doce consultas se obtuvieron los siguientes resultados:
Estado	Cantidad
resolved	8
needs_review	4
error	0
Total	12

- Las pruebas permitieron comprobar que:

    - Las consultas con información suficiente recibieron respuestas respaldadas por la documentación.
    - Las consultas sobre información no publicada fueron derivadas a revisión humana.
    - Las preguntas ambiguas no recibieron respuestas basadas en suposiciones.
    - Las consultas con varios interrogantes fueron evaluadas considerando todas sus partes.
    - Los horarios conservaron sus intervalos completos.
    - No se registraron errores técnicos en la última ejecución funcional.

- Problemas encontrados y resolución

    - Durante las pruebas se presentó un error HTTP 500 al ejecutar el workflow de n8n.
    - Luego de revisar el problema, se decidió eliminar el workflow que presentaba el error y volver a importar una versión anterior del workflow que había funcionado correctamente.
    - Después de la reimportación, se realizaron nuevas pruebas y se comprobó que el Webhook volvió a procesar las consultas correctamente.
    - La solución aplicada fue recuperar una versión funcional del workflow mediante su eliminación y posterior importación. No se atribuye la resolución del error a cambios en el prompt de Gemini.

- Decisiones y criterios acordados

    - Mantener la base de conocimiento como única fuente autorizada para responder.
    - Utilizar resolved solamente cuando exista evidencia suficiente.
    - Utilizar needs_review cuando falte información o exista ambigüedad.
    - Reservar error para problemas técnicos.
    - Mantener el contrato JSON definido para la comunicación entre n8n y Python.
    - No incorporar respuestas inventadas para evitar derivaciones a revisión humana.
    - Mantener el procesamiento por consultas individuales mientras no se implemente y valide una alternativa por lotes.

- Tareas pendientes
    - Evaluar e implementar, si resulta conveniente, la lectura única de la base de conocimiento para varias consultas.
    - Continuar verificando la estabilidad del workflow ante errores temporales de Gemini.
    - Completar la documentación de pruebas con las evidencias correspondientes.
    - Mantener actualizados los documentos de diseño y bitácora.
    - Verificar la exportación y conservación del workflow definitivo.

- Estado al finalizar la sesión

Se avanzó en la mejora del prompt y en la validación del comportamiento del sistema. La última ejecución funcional de las doce consultas presentó ocho respuestas resueltas, cuatro derivaciones a revisión humana y ningún error técnico.
La política de respuestas respaldadas por documentación y derivación de consultas incompletas o sin información suficiente quedó reflejada en el prompt de Gemini.

### Sesión del 10/12/2026

- Proyecto: Sistema inteligente de gestión de consultas.
- Equipo: Daniel Gallo, Sebastián Arellano y Pedro Leites.

### Objetivo de la sesión

Continuar con la optimización del sistema de gestión de consultas, analizar los resultados de rendimiento obtenidos con diferentes configuraciones de concurrencia y Webhooks, y simplificar la arquitectura para establecer una configuración final más sencilla y eficiente.

### Actividades realizadas

- Pruebas de rendimiento con diferentes configuraciones

Se realizaron pruebas utilizando doce consultas de la carpeta `inbox/`, modificando la cantidad de trabajadores simultáneos y la cantidad de Webhooks de n8n.

Se evaluaron configuraciones con:

- Seis trabajadores y dos Webhooks.
- Ocho trabajadores y dos Webhooks.
- Diez trabajadores y dos Webhooks.
- Seis trabajadores y tres Webhooks.

Se registraron los tiempos totales de ejecución, los tiempos acumulados de n8n, los tiempos de validación de Python y los promedios por consulta.

- Resultados de las pruebas de rendimiento

En los experimentos realizados con dos Webhooks se obtuvieron los siguientes resultados:

| Trabajadores | Webhooks | Tiempo total |
|---|---|---|
| 6 | 2 | 7.421 segundos |
| 6 | 2 | 7.588 segundos |
| 8 | 2 | 7.323 segundos |
| 10 | 2 | 7.336 segundos |
| 6 | 2 | 7.349 segundos |

En una prueba adicional con tres Webhooks y seis trabajadores se obtuvo un tiempo total de 7.253 segundos.

En la última prueba con seis trabajadores y dos Webhooks se registraron:

- Consultas procesadas: 12.
- Tiempo total de ejecución: 7.349 segundos.
- Tiempo acumulado de n8n: 42.513 segundos.
- Tiempo acumulado de validación: 0.000169 segundos.
- Tiempo promedio por consulta: 3.544 segundos.

- Análisis de los resultados

Se observó que aumentar la cantidad de trabajadores de seis a ocho o diez no produjo una mejora significativa en el tiempo total de ejecución.

También se comprobó que utilizar más Webhooks no generaba una reducción suficientemente importante como para justificar una arquitectura más compleja.

Los tiempos de validación de Python fueron prácticamente despreciables en comparación con el tiempo de comunicación y generación de respuestas en n8n y Gemini.

Se tuvo en cuenta que el tiempo acumulado de n8n corresponde a la suma de los tiempos individuales de las consultas y puede superar el tiempo total de ejecución debido al procesamiento concurrente.

- Optimización de `processor.py`

Se decidió simplificar el código Python para trabajar nuevamente con un único Webhook.

Se realizaron los siguientes cambios:

- Eliminación de la configuración `webhook_url_2`.
- Eliminación de la lógica de alternancia y distribución entre Webhooks.
- Envío de todas las consultas pendientes a una única dirección de Webhook.
- Mantenimiento de seis trabajadores simultáneos mediante `ThreadPoolExecutor`.
- Conservación de la carga de la base de conocimiento una sola vez por ejecución.
- Mantenimiento de la validación de respuestas.
- Conservación del registro de errores y del almacenamiento de resultados en `data/state.json`.
- Mantenimiento de las métricas de rendimiento.

- Mejora de la visualización de resultados en `utils.py`

Se modificó la función `mostrar_respuesta()` del archivo `utils.py` para que durante la ejecución del programa se puedan visualizar directamente en la terminal las preguntas recibidas y las respuestas generadas.

La información mostrada incluye:

- Identificador de la consulta.
- Pregunta recibida desde el archivo correspondiente.
- Estado del procesamiento (`resolved`, `needs_review` o `error`).
- Categoría asignada.
- Respuesta generada o motivo por el cual la consulta requiere revisión.

Esta mejora facilita el seguimiento de las consultas durante la ejecución, permite comprobar los resultados obtenidos y ayuda a detectar posibles errores de procesamiento.

- Actualización de la configuración

Se estableció que `config.json` debe contener únicamente los siguientes parámetros:

```json
{
  "webhook_url": "http://localhost:5678/webhook/consultas-optimizadas",
  "inbox_dir": "inbox",
  "state_file": "data/state.json"
}
```

La dirección configurada debe coincidir con el Path del único Webhook activo en n8n.

- Actualización de la documentación

Se prepararon actualizaciones para los siguientes documentos:

- `README.md`: instrucciones de configuración, requisitos y ejecución.
- `docs/diseno.md`: arquitectura con un único Webhook y seis trabajadores.
- `docs/pruebas.md`: registro de los experimentos de rendimiento y sus resultados.
- `docs/bitacora.md`: registro de las actividades realizadas durante la sesión.

### Problemas encontrados y resolución

- Se observó que aumentar la cantidad de trabajadores no garantizaba una reducción del tiempo total.
- La utilización de dos y tres Webhooks agregaba complejidad a la configuración y al código.
- Se decidió eliminar la distribución entre Webhooks y centralizar las solicitudes en una única dirección.
- Se mantuvo el procesamiento concurrente para aprovechar la posibilidad de ejecutar varias consultas simultáneamente.
- Se identificó la necesidad de visualizar las preguntas y respuestas durante la ejecución. Se mejoró `mostrar_respuesta()` en `utils.py` para facilitar el seguimiento desde la terminal.

### Decisiones y criterios acordados

- Utilizar un único Webhook de n8n.
- Mantener seis trabajadores simultáneos en Python.
- Conservar la carga única de la base de conocimiento al comienzo de cada ejecución.
- Mantener el procesamiento individual de cada consulta.
- Conservar la validación del contrato JSON.
- Mantener los estados `resolved`, `needs_review` y `error`.
- Continuar utilizando `data/state.json` para almacenar los resultados.
- Mantener las métricas de rendimiento para evaluar futuras optimizaciones.
- Mostrar las preguntas y respuestas en la terminal mediante `mostrar_respuesta()` de `utils.py`.
- Conservar las pruebas con dos y tres Webhooks como experimentos comparativos, sin incorporarlos a la arquitectura final.

### Tareas pendientes

- Ejecutar las doce consultas utilizando la nueva configuración de un único Webhook y seis trabajadores.
- Registrar los tiempos reales de ejecución de esta configuración.
- Comprobar que todas las respuestas se validen y se almacenen correctamente.
- Verificar que la visualización de preguntas y respuestas en la terminal funcione correctamente.
- Verificar que no se produzcan errores técnicos durante el procesamiento.
- Incorporar los resultados definitivos a la documentación de pruebas.
- Verificar la configuración y exportación del workflow definitivo de n8n.

### Estado al finalizar la sesión

Se analizaron diferentes configuraciones de concurrencia y distribución entre Webhooks. Los resultados mostraron que aumentar la cantidad de trabajadores o utilizar varios Webhooks no proporcionaba una mejora significativa del tiempo total de ejecución.

Como resultado, se decidió simplificar la arquitectura y establecer como configuración seleccionada un único Webhook de n8n con seis trabajadores simultáneos en Python.

Se actualizó el código de `processor.py` para eliminar la distribución entre Webhooks y mantener las funcionalidades de procesamiento, validación, persistencia y medición de tiempos.

También se mejoró la función `mostrar_respuesta()` de `utils.py` para visualizar en la terminal las preguntas recibidas, los estados de procesamiento y las respuestas generadas, facilitando el seguimiento de la ejecución.

La nueva configuración quedó preparada para realizar una prueba completa de las doce consultas y obtener las métricas definitivas de rendimiento.

### Sesión del 11/12/2026

- Proyecto: Sistema inteligente de gestión de consultas.
- Equipo: Daniel Gallo, Sebastián Arellano y Pedro Leites.

### Objetivo de la sesión

Continuar con la validación y mejora del sistema inteligente de gestión de consultas, actualizar la configuración y los criterios utilizados en el workflow de n8n y Gemini, evaluar diferentes alternativas de procesamiento y comenzar la preparación de la presentación para la defensa del proyecto final.

### Actividades realizadas

- **Actualización de los archivos JSON del workflow**

Se actualizaron los archivos JSON correspondientes al workflow de n8n, incorporando los cambios realizados durante el proceso de mejora y optimización.

Se buscó mantener actualizada la configuración del workflow y conservar una versión de los cambios realizados para facilitar su revisión, respaldo y presentación como parte de la implementación del proyecto.

- **Actualización de los criterios del prompt de Gemini**

Se revisaron y actualizaron las instrucciones del prompt utilizado por Gemini para mejorar la interpretación de las consultas y mantener la coherencia con los criterios definidos para el sistema.

Se ajustaron los criterios de procesamiento y clasificación de las respuestas, buscando que el modelo respete la información disponible en la base de conocimiento y mantenga un comportamiento consistente con las reglas establecidas en el proyecto.

- **Pruebas con diferentes configuraciones del workflow**

Se realizaron pruebas utilizando dos configuraciones diferentes de n8n:

  - Workflow de cuatro etapas.
  - Workflow de seis etapas.

El objetivo fue comparar el funcionamiento de ambas alternativas, observar el comportamiento de los nodos involucrados y evaluar las posibilidades de optimización del procesamiento de las consultas.

Estas pruebas permitieron continuar analizando la estructura del workflow y determinar qué configuración resulta más conveniente para la implementación final.

- **Mejora del resumen de procesamiento en pantalla**

Se incorporó información adicional a la visualización del resumen de procesamiento del sistema.

El objetivo fue facilitar la interpretación de los resultados obtenidos al finalizar la ejecución y proporcionar una visión general del comportamiento del procesador.

Se amplió la información presentada en pantalla para distinguir las consultas que fueron respondidas correctamente, las que fueron derivadas a revisión humana y las que presentaron errores técnicos.

Esta mejora permite consultar de forma más clara los resultados generales de cada ejecución y facilita el seguimiento y la evaluación del funcionamiento del sistema.

- **Inicio de la preparación de la defensa del proyecto final**

Se comenzó a trabajar en la presentación que se utilizará para la defensa del proyecto final.

Se inició la organización del contenido que permitirá explicar el problema abordado, los objetivos del sistema, las tecnologías utilizadas, la arquitectura implementada, el funcionamiento general y las principales decisiones técnicas adoptadas durante el desarrollo.

También se comenzó a estructurar la presentación de los resultados obtenidos y las pruebas realizadas para demostrar el funcionamiento del sistema.

### Problemas encontrados y resolución

Durante la sesión se continuó trabajando sobre distintas configuraciones del workflow y los criterios de generación de respuestas de Gemini.

Se consideró necesario comparar alternativas de cuatro y seis etapas para evaluar su funcionamiento y determinar cuál se adapta mejor a los objetivos de rendimiento y simplicidad del proyecto.

También se identificó la importancia de mejorar la información presentada al finalizar el procesamiento, de manera que los resultados puedan interpretarse fácilmente tanto durante las pruebas como en la demostración del sistema.

### Decisiones y criterios acordados

- Mantener actualizados los archivos JSON del workflow de n8n.
- Revisar y ajustar los criterios del prompt de Gemini para conservar la coherencia con las reglas de clasificación del proyecto.
- Comparar las configuraciones de cuatro y seis etapas antes de establecer la versión definitiva del workflow.
- Mejorar la información del resumen de procesamiento en pantalla, diferenciando las consultas resueltas, derivadas a revisión humana y aquellas que presentaron errores.
- Comenzar a preparar la presentación de la defensa, incluyendo los aspectos funcionales y técnicos más importantes del proyecto.
- Mantener la documentación del proyecto actualizada con los cambios realizados y las pruebas efectuadas.

### Tareas pendientes

- Continuar comparando los resultados de las pruebas realizadas con los workflows de cuatro y seis etapas.
- Determinar qué configuración se utilizará en la versión definitiva.
- Verificar que los criterios actualizados del prompt produzcan resultados coherentes con la base de conocimiento.
- Comprobar que el resumen de procesamiento muestre correctamente las cantidades de consultas resueltas, derivadas y con errores.
- Completar la presentación para la defensa del proyecto final.
- Organizar las evidencias de funcionamiento, pruebas y resultados para utilizarlas durante la exposición.
- Revisar y actualizar la documentación final del proyecto.

### Estado al finalizar la sesión

Se avanzó en la actualización de los archivos JSON del workflow y en la revisión de los criterios del prompt de Gemini. También se realizaron pruebas con dos configuraciones de n8n, una de cuatro etapas y otra de seis etapas, con el propósito de evaluar alternativas para el funcionamiento definitivo del sistema.

Se incorporó información adicional al resumen de procesamiento mostrado en pantalla, permitiendo distinguir los resultados de las consultas resueltas, derivadas a revisión humana y con errores técnicos.

Finalmente, se comenzó a preparar la presentación para la defensa del proyecto final, iniciando la organización de los contenidos técnicos y funcionales que permitirán explicar el desarrollo, la arquitectura, las decisiones adoptadas y los resultados alcanzados por el equipo.

# Sesiones del 12 y 13/12/2026

- **Proyecto:** Sistema inteligente de gestión de consultas.
- **Equipo:** Daniel Gallo, Sebastián Arellano y Pedro Leites.

## Objetivo de las sesiones

Continuar con la preparación de la defensa del proyecto final, mejorar los materiales de presentación y demostración del sistema, y realizar ajustes en la visualización de los mensajes de error en la terminal.

## Actividades realizadas

- **Desarrollo y mejora de las diapositivas de presentación**

Se continuó trabajando en la presentación que se utilizará durante la defensa del proyecto final.

Se revisó y organizó el contenido de las diapositivas, buscando presentar de manera clara el problema abordado, los objetivos, la arquitectura, las tecnologías utilizadas, el funcionamiento del sistema y los resultados obtenidos durante las pruebas.

También se realizaron ajustes en la distribución y presentación de la información para facilitar su comprensión durante la exposición.

- **Preparación de los videos de demostración**

Se trabajó en la preparación de videos que permitan mostrar el funcionamiento del sistema inteligente de gestión de consultas.

El objetivo fue contar con material audiovisual que acompañe la presentación y permita demostrar de forma práctica el procesamiento de las consultas, las respuestas generadas y los resultados obtenidos.

Estos videos servirán como evidencia del funcionamiento de la solución desarrollada y como apoyo durante la defensa.

- **Ajustes en la visualización de errores en la terminal**

Se realizaron modificaciones en los mensajes de impresión de errores del sistema para mejorar la información que se muestra cuando ocurre algún problema durante la ejecución.

Se buscó que los mensajes sean más claros y descriptivos, permitiendo identificar con mayor facilidad qué situación produjo el error y qué aspecto debe revisarse para solucionarlo.

Esta mejora apunta a facilitar las tareas de diagnóstico, depuración y seguimiento del procesamiento, especialmente durante las pruebas y la demostración del sistema.

## Problemas encontrados y resolución

Durante estas sesiones se identificó la necesidad de mejorar la presentación visual y la claridad de los materiales utilizados para explicar el proyecto.

También se consideró importante que los mensajes de error mostrados en la terminal proporcionen información suficiente para comprender qué ocurrió y orientar su resolución.

Para atender estos aspectos, se continuó ajustando las diapositivas, preparando los videos de demostración y mejorando los mensajes de impresión de errores.

## Decisiones y criterios acordados

- Continuar mejorando las diapositivas para lograr una exposición clara y ordenada.
- Utilizar videos de demostración como complemento de la presentación y evidencia del funcionamiento del sistema.
- Mantener mensajes de error descriptivos y fáciles de interpretar en la terminal.
- Procurar que la información presentada durante la defensa sea coherente con la implementación y las pruebas realizadas.
- Mantener actualizados los materiales y la documentación del proyecto.

## Estado al finalizar las sesiones

Durante los días 12 y 13 de diciembre se avanzó en la preparación de la defensa del proyecto final mediante el trabajo sobre las diapositivas de presentación y los videos de demostración.

Además, se realizaron ajustes en los mensajes de impresión de errores en la terminal, buscando mejorar su claridad y facilitar la identificación de problemas durante la ejecución.

Estas actividades permitieron continuar preparando los materiales necesarios para explicar y demostrar el funcionamiento del sistema, así como mejorar la información disponible para el diagnóstico de errores.