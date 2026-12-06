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
