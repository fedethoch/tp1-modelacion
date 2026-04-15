# Punto 1.c.i
# Puente 1: funcion partida con 3 tramos
# - 2 lineales para margenes
# - 1 polinomio interpolante para la zona central

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def transformar_puente(nombre_archivo):
    datos = np.loadtxt(BASE_DIR / nombre_archivo, delimiter=",")

    p1 = datos[0].copy()
    p2 = datos[1].copy()
    puntos = datos[2:].copy()

    # Pasar de sistema imagen a cartesiano
    p1[1] = -p1[1]
    p2[1] = -p2[1]
    puntos[:, 1] = -puntos[:, 1]

    # Trasladar
    puntos = puntos - p1
    p2 = p2 - p1
    p1 = np.array([0.0, 0.0])

    # Rotar para alinear P1P2 con eje x
    angulo = np.arctan2(p2[1], p2[0])
    R = np.array([
        [np.cos(-angulo), -np.sin(-angulo)],
        [np.sin(-angulo),  np.cos(-angulo)]
    ])

    puntos = puntos @ R.T
    p2 = p2 @ R.T

    # Escalar a metros usando P1P2 = 20 m
    escala = 20.0 / np.linalg.norm(p2)
    puntos = puntos * escala
    p2 = p2 * escala

    # Limpiar ruido numérico
    puntos[np.abs(puntos) < 1e-10] = 0.0
    p2[np.abs(p2) < 1e-10] = 0.0

    return puntos, p1, p2


# ===== 1) Obtener puntos transformados =====
puntos, P1, P2 = transformar_puente("Tabla1.csv")

# Nos quedamos solo con los puntos dentro del vano del puente: 0 <= x <= 20
puntos_utiles = puntos[(puntos[:, 0] >= 0) & (puntos[:, 0] <= 20)]

# En este caso, para el puente 1 quedan 6 puntos centrales
# Los ordenamos por x
puntos_utiles = puntos_utiles[np.argsort(puntos_utiles[:, 0])]

x_c = puntos_utiles[:, 0]
y_c = puntos_utiles[:, 1]

# ===== 2) Tramo izquierdo lineal =====
A = puntos_utiles[0]   # primer punto interior
m1 = A[1] / A[0]
b1 = 0.0

# ===== 3) Tramo central interpolante =====
# Polinomio interpolante de grado 5 usando matriz de Vandermonde
V = np.vander(x_c, N=len(x_c), increasing=False)
coef_central = np.linalg.solve(V, y_c)

# ===== 4) Tramo derecho lineal =====
B = puntos_utiles[-1]  # ultimo punto interior
m3 = (P2[1] - B[1]) / (P2[0] - B[0])
b3 = B[1] - m3 * B[0]

# ===== 5) Definir funcion partida =====
def f_puente1(x):
    x = np.asarray(x)
    y = np.zeros_like(x, dtype=float)

    tramo1 = (x >= 0) & (x <= A[0])
    tramo2 = (x >= A[0]) & (x <= B[0])
    tramo3 = (x >= B[0]) & (x <= P2[0])

    y[tramo1] = m1 * x[tramo1] + b1
    y[tramo2] = np.polyval(coef_central, x[tramo2])
    y[tramo3] = m3 * x[tramo3] + b3

    return y


# ===== 6) Mostrar ecuaciones =====
print("Punto 1.c.i - Puente 1")
print("\nTramo 1 (margen izquierda):")
print(f"f1(x) = {m1:.7f} x + {b1:.7f}    para 0 <= x <= {A[0]:.4f}")

print("\nTramo 2 (interpolacion central, grado 5):")
print("f2(x) =")
grado = len(coef_central) - 1
for i, c in enumerate(coef_central):
    exp = grado - i
    print(f"  {c:.12f} * x^{exp}")

print(f"para {A[0]:.4f} <= x <= {B[0]:.4f}")

print("\nTramo 3 (margen derecha):")
print(f"f3(x) = {m3:.7f} x + {b3:.7f}    para {B[0]:.4f} <= x <= {P2[0]:.4f}")


# ===== 7) Graficar =====
x_plot = np.linspace(0, 20, 600)
y_plot = f_puente1(x_plot)

plt.figure(figsize=(8, 5))
plt.scatter(puntos[:, 0], puntos[:, 1], s=40, label="Puntos transformados")
plt.scatter(puntos_utiles[:, 0], puntos_utiles[:, 1], s=55, label="Puntos usados en 1.c.i")
plt.plot(x_plot, y_plot, linewidth=2, label="Funcion partida")
plt.scatter([P1[0], P2[0]], [P1[1], P2[1]], marker="s", s=80, label="P1 y P2")

plt.xlabel("x [m]")
plt.ylabel("y [m]")
plt.title("Punto 1.c.i - Puente 1")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()