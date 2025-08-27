# Programa para calcular la ecuación de la recta dados dos puntos

x1 = float(input("Ingresa x1: "))
y1 = float(input("Ingresa y1: "))
x2 = float(input("Ingresa x2: "))
y2 = float(input("Ingresa y2: "))

# Calculamos pendiente (m)
m = (y2 - y1) / (x2 - x1)

# Usamos la forma y = mx + b -> despejamos b
b = y1 - (m * x1)

print(f"La pendiente de la recta es m = {m}")
print(f"La ecuación de la recta es: y = {m}x + {b}")