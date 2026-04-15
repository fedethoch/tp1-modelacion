# Punto 1.b
# Limpieza y transformacion de los datos para ambos puentes

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def transformar_y_limpiar(nombre_archivo, puntos_a_quitar_1based, nombre_salida):
    # Cargar datos originales
    datos = np.loadtxt(BASE_DIR / nombre_archivo, delimiter=",")

    # Guardamos copia por si queremos referenciar indices originales
    datos_originales = datos.copy()

    # P1 y P2 son los puntos 1 y 2 del archivo
    p1 = datos[0].copy()
    p2 = datos[1].copy()

    # Pasar de coordenadas de imagen a sistema cartesiano
    datos[:, 1] = -datos[:, 1]
    p1[1] = -p1[1]
    p2[1] = -p2[1]

    # Trasladar para que P1 sea el origen
    datos = datos - p1
    p2_local = p2 - p1

    # Angulo de rotacion para alinear P1P2 con eje x
    angulo = np.arctan2(p2_local[1], p2_local[0])

    R = np.array([
        [np.cos(-angulo), -np.sin(-angulo)],
        [np.sin(-angulo),  np.cos(-angulo)]
    ])

    # Rotar todos los puntos
    datos_rot = datos @ R.T
    p2_rot = p2_local @ R.T

    # Escalar a metros usando P1P2 = 20 m
    escala = 20.0 / np.linalg.norm(p2_rot)
    datos_m = datos_rot * escala
    p2_m = p2_rot * escala

    # Limpieza numerica
    datos_m[np.abs(datos_m) < 1e-10] = 0.0
    p2_m[np.abs(p2_m) < 1e-10] = 0.0

    # Quitar puntos indicados (indices originales, empezando en 1)
    mascara = np.ones(len(datos_m), dtype=bool)
    for idx in puntos_a_quitar_1based:
        mascara[idx - 1] = False

    datos_limpios = datos_m[mascara]

    # Ordenar por x
    datos_limpios = datos_limpios[np.argsort(datos_limpios[:, 0])]

    # Guardar tabla limpia
    np.savetxt(
        BASE_DIR / nombre_salida,
        datos_limpios,
        delimiter=",",
        header="x_m,y_m",
        comments=""
    )

    return {
        "datos_originales": datos_originales,
        "datos_transformados": datos_m,
        "datos_limpios": datos_limpios,
        "angulo_deg": np.degrees(angulo),
        "escala": escala,
        "p1_final": np.array([0.0, 0.0]),
        "p2_final": p2_m
    }


def graficar_resultado(resultado, titulo):
    datos_t = resultado["datos_transformados"]
    datos_l = resultado["datos_limpios"]
    p1 = resultado["p1_final"]
    p2 = resultado["p2_final"]

    plt.figure(figsize=(8, 5))

    plt.scatter(
        datos_t[:, 0], datos_t[:, 1],
        s=35, alpha=0.35, label="Todos los puntos transformados"
    )

    plt.scatter(
        datos_l[:, 0], datos_l[:, 1],
        s=55, label="Puntos limpios"
    )

    plt.scatter(
        [p1[0], p2[0]], [p1[1], p2[1]],
        s=80, marker="s", label="P1 y P2 de referencia"
    )

    plt.text(p1[0], p1[1], " P1", fontsize=10)
    plt.text(p2[0], p2[1], " P2", fontsize=10)

    plt.xlabel("x [m]")
    plt.ylabel("y [m]")
    plt.title(titulo)
    plt.grid(True, alpha=0.3)
    plt.axis("equal")
    plt.legend()
    plt.tight_layout()
    plt.show()


# ===== Puente 1 =====
# Se eliminan:
# 1 y 2 -> P1 y P2 (referencia)
# 11 y 12 -> puntos del cierre del contorno, no pertenecen a la curva funcional principal
resultado1 = transformar_y_limpiar(
    "Tabla1.csv",
    puntos_a_quitar_1based=[1, 2, 11, 12],
    nombre_salida="Tabla1_transformada_limpia.csv"
)

# ===== Puente 2 =====
# Se eliminan:
# 1 y 2 -> P1 y P2 (referencia)
resultado2 = transformar_y_limpiar(
    "Tabla2.csv",
    puntos_a_quitar_1based=[1, 2],
    nombre_salida="Tabla2_transformada_limpia.csv"
)

# Graficos
graficar_resultado(resultado1, "Punto 1.b - Puente 1 (datos limpios y transformados)")
graficar_resultado(resultado2, "Punto 1.b - Puente 2 (datos limpios y transformados)")

# Mostrar informacion
print("=== PUENTE 1 ===")
print(f"Angulo de rotacion: {resultado1['angulo_deg']:.6f} grados")
print(f"Escala: {resultado1['escala']:.6f} m/pixel")
print(f"P1 final: {resultado1['p1_final']}")
print(f"P2 final: {resultado1['p2_final']}")
print("Archivo guardado: Tabla1_transformada_limpia.csv")

print("\n=== PUENTE 2 ===")
print(f"Angulo de rotacion: {resultado2['angulo_deg']:.6f} grados")
print(f"Escala: {resultado2['escala']:.6f} m/pixel")
print(f"P1 final: {resultado2['p1_final']}")
print(f"P2 final: {resultado2['p2_final']}")
print("Archivo guardado: Tabla2_transformada_limpia.csv")