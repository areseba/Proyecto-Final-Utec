# Bitácora del equipo

## Integrantes y acuerdos

Integrantes

- Daniel Gallo
- Sebastián Arellno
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
