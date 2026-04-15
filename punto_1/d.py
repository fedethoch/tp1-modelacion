# Punto 1.d
# Resumen grafico del procedimiento final sobre la imagen rotada y en el sistema local.

import numpy as np
import matplotlib.pyplot as plt


# 1. Cargar datos
archivo_tabla = "../Tabla1.csv"
datos = np.loadtxt(archivo_tabla, delimiter=",")

# 2. Separar base y curva
base = datos[0:2, :]
curva = datos[2:, :]

# 3. Calcular angulo de la base
dx = base[1, 0] - base[0, 0]
dy = base[1, 1] - base[0, 1]
angulo = np.arctan2(dy, dx)

# 4. Definir origen
origen = base[0, :].copy()

# 5. Pasar a sistema cartesiano
curva_cart = curva.copy()
origen_cart = origen.copy()
curva_cart[:, 1] = -curva_cart[:, 1]
origen_cart[1] = -origen_cart[1]

# 6. Trasladar y rotar
curva_trasladada = curva_cart - origen_cart
matriz_rotacion = np.array([
    [np.cos(-angulo), -np.sin(-angulo)],
    [np.sin(-angulo),  np.cos(-angulo)]
])
curva_local = curva_trasladada @ matriz_rotacion.T

# 7. Ordenar segun x
indices_orden = np.argsort(curva_local[:, 0])
curva_local = curva_local[indices_orden, :]

# 8. Interpolar
x_datos = curva_local[:, 0]
y_datos = curva_local[:, 1]
x_interp = np.linspace(np.min(x_datos), np.max(x_datos), 400)
y_interp = np.interp(x_interp, x_datos, y_datos)

# 9. Integrar con trapecios
area = 0.0
for i in range(len(x_interp) - 1):
    base_trapecio = x_interp[i + 1] - x_interp[i]
    altura_promedio = (y_interp[i] + y_interp[i + 1]) / 2
    area = area + base_trapecio * altura_promedio

# 10. Cargar imagen rotada
imagen = plt.imread("../Puente1_Rotada.png")

# 11. Graficar
plt.figure(figsize=(14, 5))

plt.subplot(1, 2, 1)
plt.imshow(imagen)
plt.title("Punto 1.d - Imagen rotada")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.plot(x_interp, y_interp, color="gold", linewidth=2.5, label="Curva interpolada")

x_barras = np.linspace(np.min(x_interp), np.max(x_interp), 6)
y_barras = np.interp(x_barras, x_interp, y_interp)

for i in range(len(x_barras)):
    plt.plot([x_barras[i], x_barras[i]], [0, y_barras[i]], color="orange", linewidth=1.5)

plt.fill_between(x_interp, 0, y_interp, color="gold", alpha=0.2, label="Area")
plt.xlabel("x local")
plt.ylabel("y local")
plt.title("Punto 1.d - Modelo final")
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()
plt.show()

# 12. Mostrar resultados
print("Punto 1.d")
print("Resumen del procedimiento:")
print("1. Lectura de Tabla1.csv")
print("2. Definicion de base y curva")
print("3. Cambio de sistema de coordenadas")
print("4. Interpolacion lineal")
print("5. Integracion numerica por trapecios")
print("Area final aproximada:", area)
