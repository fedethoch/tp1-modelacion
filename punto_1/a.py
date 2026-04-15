# Punto 1.a
# Graficar los puntos de Tabla1.csv y Tabla2.csv en ejes cartesianos x e y.

import numpy as np
import matplotlib.pyplot as plt


# Cargar datos
tabla1 = np.loadtxt("Tabla1.csv", delimiter=",")
tabla2 = np.loadtxt("Tabla2.csv", delimiter=",")


# Grafico de Tabla1.csv
plt.figure(figsize=(7, 5))
plt.plot(tabla1[:, 0], tabla1[:, 1], "o")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Puntos de Tabla1.csv")
plt.grid(True, alpha=0.3)
plt.axis("equal")
plt.show()


# Grafico de Tabla2.csv
plt.figure(figsize=(7, 5))
plt.plot(tabla2[:, 0], tabla2[:, 1], "o")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Puntos de Tabla2.csv")
plt.grid(True, alpha=0.3)
plt.axis("equal")
plt.show()


print("Punto 1.a")
print("Se generaron los graficos de puntos para Tabla1.csv y Tabla2.csv.")
