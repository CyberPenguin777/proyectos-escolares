import timeit

# Método 1: Suma iterativa
def suma_iterativa(n):
    suma = 0
    for i in range(1, n + 1):
        suma += i
    return suma

# Método 2: Suma con fórmula matemática
def suma_formula(n):
    return (n * (n + 1)) // 2

# Medición del tiempo de ejecución
n = 10000000  # Puedes modificar el valor de N

tiempo_iterativo = timeit.timeit(lambda: suma_iterativa(n), number=10)
tiempo_formula = timeit.timeit(lambda: suma_formula(n), number=10)

print(f"Tiempo (iterativo): {tiempo_iterativo:.6f} segundos")
print(f"Tiempo (fórmula): {tiempo_formula:.6f} segundos")