import numpy as np
import timeit
import math

# Configuración de la constelación de satélites
num_satelites = 100000
# Anomalía media (m) entre 0 y 2 pi
m_arr = np.random.uniform(0, 2 * np.pi, num_satelites)
# Excentricidad (e) entre 0 y 0.9 (órbitas variadas)
e_arr = np.random.uniform(0, 0.9, num_satelites)

# Método 1: Procesamiento serial (optimización algorítmica con ciclo for)
def resolver_kepler_serial(m_list, e_list):
    e_result = []
    for i in range(len(m_list)):
        m = m_list[i]
        e = e_list[i]
        
        # Newton-Raphson inicial
        e_anom = m
        for _ in range(10): # 10 iteraciones suelen bastar para precisión doble
            f = e_anom - e * math.sin(e_anom) - m
            df = 1 - e * math.cos(e_anom)
            e_anom = e_anom - f / df
        e_result.append(e_anom)
    return e_result

# Método 2: Procesamiento vectorizado (optimización de alto nivel con NumPy)
def resolver_kepler_vectorizado(m, e):
    e_anom = m.copy()
    # Realizamos 10 iteraciones sobre el arreglo completo simultáneamente
    for _ in range(10):
        # NumPy maneja el seno y coseno sobre todo el arreglo en C (bajo nivel)
        f = e_anom - e * np.sin(e_anom) - m
        df = 1 - e * np.cos(e_anom)
        e_anom = e_anom - f / df
    return e_anom

print(f"--- Simulación de constelación de {num_satelites} satélites ---")

# Medición serial
t_serial = timeit.timeit(lambda: resolver_kepler_serial(m_arr, e_arr), number=1)
print(f"Tiempo serial (for + Newton-Raphson): {t_serial:.6f} s")

# Medición vectorizada
t_vector = timeit.timeit(lambda: resolver_kepler_vectorizado(m_arr, e_arr), number=1)
print(f"Tiempo vectorizado (NumPy vectorization): {t_vector:.6f} s")

if t_vector > 0:
    print(f"\n¡Optimización de alto nivel lograda! Factor de aceleración: {t_serial / t_vector:.2f}x")
else:
    print("\nEl tiempo vectorizado fue demasiado pequeño para medir con precisión en 1 ejecución.")

# Verificación de consistencia
res_serial = resolver_kepler_serial(m_arr[:5], e_arr[:5])
res_vector = resolver_kepler_vectorizado(m_arr[:5], e_arr[:5])

print(f"\n{'Satélite':<10} | {'Resultado serial':<22} | {'Resultado vectorizado':<22} | {'Diferencia'}")
print("-" * 85)
for i in range(5):
    diff = res_serial[i] - res_vector[i]
    print(f"{i+1:<10} | {res_serial[i]:<22.15f} | {res_vector[i]:<22.15f} | {diff:.15e}")