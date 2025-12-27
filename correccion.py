mensaje = "Hola Mundo, Mundo"
# Reemplazar TODAS las apariciones
nuevo = mensaje.replace("Mundo", "Python")
print(nuevo)
# Salida : "Hola Python, Python"

# Reemplazar solo UNA vez
uno_solo = mensaje.replace("Mundo", "Developer", 1)
print(uno_solo)
# Salida: "Hola Developer, Mundo"

