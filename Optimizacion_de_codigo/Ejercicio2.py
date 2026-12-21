import random
import timeit

# Configuración del experimento
tamano_lista = 1000000
lista = random.sample(range(1, 10000000), tamano_lista)
conjunto = set(lista)

# Elementos a buscar en diferentes posiciones
inicio = lista[0]
medio = lista[tamano_lista // 2]
final = lista[-1]

# Métodos de búsqueda

# Método 1: Búsqueda lineal
def busqueda_lineal(lista_input, objetivo):
    for num in lista_input:
        if num == objetivo:
            return True
    return False

# Método 2: Búsqueda con conjunto
def busqueda_conjunto(conjunto_input, objetivo):
    return objetivo in conjunto_input

def medir_escenario(nombre, objetivo):
    print(f"\n--- Escenario: elemento al {nombre} ---")
    
    # Medición de búsqueda lineal
    t_lineal = timeit.timeit(lambda: busqueda_lineal(lista, objetivo), number=10)
    
    # Medición de búsqueda con conjunto (usando el conjunto ya creado para medir solo la búsqueda)
    t_conjunto = timeit.timeit(lambda: busqueda_conjunto(conjunto, objetivo), number=10)
    
    print(f"Búsqueda lineal: {t_lineal:.8f} s")
    print(f"Búsqueda con set:  {t_conjunto:.8f} s")
    print(f"Mejora: {t_lineal / t_conjunto:.2f}x más rápido con set")

# Ejecución de escenarios
print(f"Realizando comparativa para una lista de {tamano_lista} elementos...")
medir_escenario("inicio", inicio)
medir_escenario("medio", medio)
medir_escenario("final", final)