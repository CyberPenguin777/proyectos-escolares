import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chisquare

# ==============================
# MÉTODO 1: CONGRUENCIA LINEAL
# ==============================
def congruencia_lineal (a=1103515245, c=12345, m=2**31, seed=123, n=1000):
    """Genera n números pseudoaleatorios usando congruencia lineal."""
    x = np.zeros(n)
    x[0] = seed
    for i in range(1, n):
        x[i] = (a * x[i-1] + c) % m
    return x / m

# ============================
# MÉTODO 2: CUADRADO MEDIO
# ============================
def cuadrado_medio(seed=5731, n=1000):
    """
    Cuadrado medio clásico:
    - Semilla de 4 dígitos
    - Extrae 4 dígitos centrales
    - Normaliza entre 0 y 1
    """
    x = np.zeros(n)
    x[0] = seed
    for i in range(1, n):
        cuadrado = int(x[i-1]**2)
        s = str(cuadrado).zfill(8)   # 8 dígitos asegurados
        medio = int(s[2:6])           # 4 dígitos centrales
        x[i] = medio
    return x / 9999

# ============================
# PRUEBAS ESTADÍSTICAS
# ============================
def prueba_uniformidad(datos):
    """Prueba Chi-cuadrado de uniformidad."""
    freq, _ = np.histogram(datos, bins=10)
    chi, p = chisquare(freq)
    return chi, p

def prueba_corridas(datos):
    """Prueba de aleatoriedad e independencia por corridas."""
    corridas = 1
    media = np.mean(datos)
    secuencia = ['A' if x>media else 'B' for x in datos]
    for i in range(1, len(secuencia)):
        if secuencia[i] != secuencia[i-1]:
            corridas +=1
    return corridas

# ============================
# SIMULACIÓN MONTE CARLO
# ============================
def simular_enemigos(num_enemigos=200):
    """
    Simula la aparición de enemigos en un juego 2D usando Monte Carlo.
    - Posiciones aleatorias en 0-100
    - Tipos de enemigos con probabilidades
    """
    tipos = ['Normal','Rápido','Jefe']
    prob = [0.7,0.25,0.05]
    posiciones = np.random.rand(num_enemigos,2)*100
    tipos_asignados = np.random.choice(tipos,num_enemigos,p=prob)
    return posiciones, tipos_asignados

# ============================
# GRAFICAR
# ============================
def graficar_todo(nums, titulo):
    # Diagrama de dispersión
    plt.figure(figsize=(6,3))
    plt.scatter(range(len(nums)), nums, s=10, alpha=0.6)
    plt.title(f"Dispersión – {titulo}")
    plt.xlabel("Índice")
    plt.ylabel("Valor generado")
    plt.grid(True)
    plt.show()

    # Histograma
    plt.figure(figsize=(6,3))
    plt.hist(nums, bins=10, edgecolor='black', alpha=0.7)
    plt.title(f"Histograma – {titulo}")
    plt.xlabel("Valor")
    plt.ylabel("Frecuencia")
    plt.grid(True)
    plt.show()

# ============================
# EJECUCIÓN PRINCIPAL
# ============================
if __name__ == "__main__":
    n = 1000

    # congruencia lineal
    print("=== MÉTODO CONGRUENCIA LINEAL ===")
    nums1 = congruencia_lineal (n=n)
    print("Primeros 20 números:", np.round(nums1[:20],4))
    chi1,p1 = prueba_uniformidad(nums1)
    corr1 = prueba_corridas(nums1)
    print(f"Chi-cuadrado: {chi1:.3f} | p-valor: {p1:.3f}")
    print(f"Corridas: {corr1}")
    graficar_todo(nums1, "congruencia lineal")

    # Cuadrado medio
    print("\n=== MÉTODO CUADRADO MEDIO ===")
    nums2 = cuadrado_medio(n=n)
    print("Primeros 20 números:", np.round(nums2[:20],4))
    chi2,p2 = prueba_uniformidad(nums2)
    corr2 = prueba_corridas(nums2)
    print(f"Chi-cuadrado: {chi2:.3f} | p-valor: {p2:.3f}")
    print(f"Corridas: {corr2}")
    graficar_todo(nums2, "Cuadrado medio")

    # Monte Carlo
    print("\n=== SIMULACIÓN MONTE CARLO ===")
    posiciones, tipos = simular_enemigos()
    print("Primeros 10 enemigos:")
    for i in range(10):
        print(f"Enemigo {i+1}: Pos=({posiciones[i,0]:.2f},{posiciones[i,1]:.2f}), Tipo={tipos[i]}")

    colores = {'Normal':'green','Rápido':'blue','Jefe':'red'}
    plt.figure(figsize=(6,6))
    for i in range(len(tipos)):
        plt.scatter(posiciones[i,0], posiciones[i,1], color=colores[tipos[i]], alpha=0.7)
    plt.title("Simulación Monte Carlo - Enemigos")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()

    print("\nSimulación completada exitosamente.")


