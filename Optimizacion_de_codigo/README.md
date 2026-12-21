# Bitácora de optimización de código
# Unidad 3 de Lenguajes y Autómatas II

Este repositorio contiene los ejercicios prácticos desarrollados para la unidad de **Optimización** en la asignatura de **Lenguajes y Autómatas II** (Ingeniería en Sistemas Computacionales). El objetivo principal es experimentar con diferentes niveles de optimización, desde la mejora algorítmica básica hasta técnicas avanzadas de vectorización de hardware.

## 🚀 Contenido del proyecto:

El repositorio se divide en tres experimentos clave que demuestran la evolución de la eficiencia computacional:

### 1. [Ejercicio1.py](Ejercicio1.py) - Optimización algorítmica (suma de peries)
Comparativa entre el enfoque de **Fuerza Bruta (Iterativo)** y el **Modelo Matemático (Fórmula de Gauss)**.
*   **Complejidad:** Reducción de $O(n)$ a $O(1)$.
*   **Concepto:** Strength reduction y paradigmas matemáticos.

### 2. [Ejercicio2.py](Ejercicio2.py) - Estructuras de datos (búsqueda en colecciones)
Análisis de latencia entre la **Búsqueda Lineal** en listas y la **Búsqueda Indexada** en conjuntos (`sets`).
*   **Complejidad:** Reducción de $O(n)$ a $O(1)$ promedio.
*   **Concepto:** Tablas Hash (DASH) y compromiso espacio-tiempo (*space-time tradeoff*).

### 3. [Ejercicio3.py](Ejercicio3.py) - Optimización de alto nivel (vectorización)
Simulación de una constelación de 100,000 satélites resolviendo la **Ecuación de Kepler** mediante el método de Newton-Raphson.
*   **Técnica:** Comparativa entre procesamiento **Serial** (ciclos for) y **Vectorizado** (NumPy).
*   **Concepto:** Instrucciones SIMD (*Single Instruction, Multiple Data*) y paralelismo de datos a nivel de hardware.

## 🛠️ Tecnologías utilizadas

*   **Lenguaje:** Python 3.x
*   **Librerías de Análisis:** `timeit` (Benchmarking de precisión)
*   **Librerías Científicas:** `NumPy` (Computación numérica y vectorización)
*   **Librerías Matemáticas:** `math`, `random`

## 💻 Cómo ejecutar los ejercicios

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/20pedro01/Optimizacion_de_codigo.git
    cd Optimizacion_de_codigo
    ```

2.  **Instalar dependencias (necesario para el Ejercicio 3):**
    ```bash
    pip install numpy
    ```

3.  **Ejecutar los scripts:**
    ```bash
    python Ejercicio1.py
    python Ejercicio2.py
    python Ejercicio3.py
    ```

## 👨‍💻 Autor

*   **Alumno:** Cauich Pat Pedro Antonio
*   **Institución:** TECNM Campus Valladolid (ITSVA)
*   **Asignatura:** Lenguajes y Autómatas II
*   **Docente:** José Leonel Pech May

---
> "La optimización al igual que la programación es un arte y no se ha podido sistematizar del todo."
