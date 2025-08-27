# Programa para promedio del alumno

nombre = input("Nombre del alumno: ")
boleta = input("Número de boleta: ")

# Pedimos 5 calificaciones
calificaciones = []
for i in range(5):
    cal = float(input(f"Ingrese la calificación {i+1}: "))
    calificaciones.append(cal)

# Calculamos el promedio
promedio = sum(calificaciones) / 5

print(f"Alumno: {nombre}")
print(f"Boleta: {boleta}")
print(f"Promedio: {promedio:.2f}")