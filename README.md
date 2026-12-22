# Proyectos escolares

16 prácticas de Ingeniería en Sistemas Computacionales. Cada proyecto se ejecuta de forma independiente.

| Circuito de la pantalla LCD | Topología de la red inalámbrica |
| :---: | :---: |
| [![Circuito de la pantalla LCD](lcd-con-arduino/assets/circuito.png)](lcd-con-arduino/) | [![Topología de la red inalámbrica](configuracion-wlan/images/ImagenRouter.png)](configuracion-wlan/) |

## Aplicaciones y sistemas

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Bot universitario](bot-universitario/) | Python, MySQL, Telegram Bot | Consulta de requisitos y seguimiento de trámites en Telegram. |
| [Gestión clínica en PHP](gestion-clinica-php/) | PHP, MySQL | Gestión de pacientes y especialistas desde el navegador. |
| [Gestión clínica en Java](gestion-clinica-java/) | Java, MySQL | Acceso por consola a la misma base de datos que utiliza la aplicación web. |

## Simulación y métodos numéricos

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Generador de variables aleatorias](variables-aleatorias/) | Python | Efecto de los parámetros de una distribución sobre una muestra aleatoria. |
| [Simulación de lesiones en el fútbol](lesiones-en-futbol/) | Python | Estimación de bajas según la actividad de cada futbolista. |
| [Generación de números pseudoaleatorios](numeros-pseudoaleatorios/) | Python | Análisis de secuencias pseudoaleatorias y su uso en un escenario de juego. |
| [Simulación de entregas](simulacion-de-entregas/) | Python | Comparación de tiempos de entrega simulados y observados. |
| [Sistemas de ecuaciones lineales](sistemas-de-ecuaciones/) | Java | Comparación de soluciones directas e iterativas de un sistema lineal. |

## Programación y compiladores

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Código de tres direcciones](codigo-de-tres-direcciones/) | HTML | Descomposición de expresiones en instrucciones con variables temporales. |
| [Optimización de código](optimizacion-de-codigo/) | Python | Medición del tiempo de ejecución de algoritmos equivalentes. |
| [Excepciones en operaciones bancarias](excepciones-bancarias-java/) | Java | Recuperación ante errores de entrada en una aplicación bancaria. |

## Arquitectura de computadoras y redes

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Estadísticas de cuatro enteros](estadisticas-en-ensamblador/) | Ensamblador x86 | Cálculo de la media y los extremos con instrucciones de procesador. |
| [Ahorro para el retiro en ensamblador](ahorro-para-el-retiro/) | Ensamblador x86 | Proyección del ahorro a partir de las aportaciones y la tasa de interés. |
| [Máximo y mínimo de un arreglo](extremos-en-arreglos/) | HTML, MASM x64 | Búsqueda de extremos en memoria mediante comparaciones y saltos. |
| [Pantalla LCD con Arduino](lcd-con-arduino/) | C++ | Control del texto y del intervalo entre mensajes en una pantalla LCD. |
| [Configuración de redes WLAN](configuracion-wlan/) | JavaScript | Configuración de redes inalámbricas domésticas y de campus. |

## Preparación del entorno

Descarga y descomprime el ZIP o clona el repositorio.

```bash
git clone https://github.com/CyberPenguin777/proyectos-escolares.git
cd proyectos-escolares
```

Ejecuta los comandos de cada práctica desde su carpeta. Para las aplicaciones clínicas usa una base de datos local con registros ficticios.

### Entorno virtual de Python

En macOS o Linux ejecuta `python3 -m venv .venv` y luego `source .venv/bin/activate`. En PowerShell usa `py -m venv .venv` y `.venv\Scripts\Activate.ps1`. Con el entorno activo puedes sustituir `python3` por `python`.
