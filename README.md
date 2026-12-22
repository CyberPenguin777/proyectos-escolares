# Proyectos escolares

Estas 16 prácticas de Ingeniería en Sistemas Computacionales están agrupadas por área. Abre el título de cada una para consultar su objetivo, el procedimiento y una prueba de ejemplo.

## Cómo empezar

Descarga el ZIP del repositorio y descomprímelo o usa Git.

```bash
git clone https://github.com/CyberPenguin777/proyectos-escolares.git
cd proyectos-escolares
```

Abre una terminal en la carpeta de la práctica elegida. Cada proyecto es independiente. Para Python, crea un entorno con `python3 -m venv .venv` y actívalo con `source .venv/bin/activate` en macOS o Linux. En Windows usa `py -m venv .venv` y luego `.venv\Scripts\Activate.ps1` en PowerShell. Dentro del entorno puedes usar `python` en lugar de `python3`.

Para las aplicaciones clínicas utiliza una instancia local de MySQL con datos ficticios. No publiques tus credenciales. Para el bot, deja el archivo `.env` fuera de Git.

## Contenido por área

### Aplicaciones y sistemas

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Bot universitario](bot-universitario/) | Python, MySQL, Telegram Bot | Orienta al estudiante sobre servicio social, residencia profesional y titulación. |
| [Gestión clínica en PHP](gestion-clinica-php/) | PHP, MySQL | Aplicación web CRUD para administrar pacientes y especialistas de un centro clínico. |
| [Gestión clínica en Java](gestion-clinica-java/) | Java, MySQL | Versión de consola para gestionar la base de datos de un centro clínico. |

### Simulación y métodos numéricos

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Generador de variables aleatorias](variables-aleatorias/) | Python | Herramienta con interfaz gráfica para distribuciones Bernoulli, Binomial, Poisson, Exponencial, Gamma y Beta. |
| [Simulación de lesiones en el fútbol](lesiones-en-futbol/) | Python | Simulación de lesiones deportivas mediante distribución de Poisson. |
| [Generación de números pseudoaleatorios](numeros-pseudoaleatorios/) | Python | Métodos de congruencia lineal, cuadrado medio y Monte Carlo. |
| [Simulación de entregas](simulacion-de-entregas/) | Python | Compara los tiempos de entrega simulados con los registrados en un estudio de campo. |
| [Sistemas de ecuaciones lineales](sistemas-de-ecuaciones/) | Java | Implementaciones para resolver sistemas de ecuaciones lineales. |

### Lenguajes, compiladores y optimización

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Código de tres direcciones](codigo-de-tres-direcciones/) | HTML | Ejercicios de código intermedio en tres direcciones (TAC). |
| [Optimización de código](optimizacion-de-codigo/) | Python | Prácticas de técnicas de optimización de código. |
| [Excepciones en operaciones bancarias](excepciones-bancarias-java/) | Java | Programa de gestión bancaria orientado al manejo de excepciones. |

### Bajo nivel, redes y hardware

| Proyecto | Tecnologías | Descripción |
| :--- | :--- | :--- |
| [Estadísticas de cuatro enteros](estadisticas-en-ensamblador/) | Ensamblador x86 | Cálculo de suma, promedio, mayor y menor de cuatro números en ensamblador. |
| [Ahorro para el retiro en ensamblador](ahorro-para-el-retiro/) | Ensamblador x86 | Compara las versiones modular y monolítica de un simulador de ahorro. |
| [Máximo y mínimo de un arreglo](extremos-en-arreglos/) | HTML, MASM x64 | Diapositivas web para explicar valores extremos en arreglos con ensamblador. |
| [Pantalla LCD con Arduino](lcd-con-arduino/) | C++ | Práctica de control de pantalla LCD con Arduino. |
| [Configuración de redes WLAN](configuracion-wlan/) | JavaScript | Presentación web sobre configuración de redes WLAN. |
