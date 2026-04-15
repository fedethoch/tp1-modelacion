# Punto 1 completo
# Ejecuta los incisos a, b, c y d en orden.

import runpy


print("Ejecutando punto 1.a")
runpy.run_path("a.py", run_name="__main__")

print("Ejecutando punto 1.b")
runpy.run_path("b.py", run_name="__main__")

print("Ejecutando punto 1.c")
runpy.run_path("c.py", run_name="__main__")

print("Ejecutando punto 1.d")
runpy.run_path("d.py", run_name="__main__")
