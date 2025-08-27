# Programa para calcular insumos de un banquete

evento = input("Nombre del evento: ")
fecha = input("Fecha del evento: ")
asistentes = int(input("Número de asistentes: "))

# Cálculos
agua = asistentes * 1.5   # litros de agua de jamaica
carne = asistentes * 350  # gramos de carne
salsa = agua * 0.25       # salsa es el 25% del agua

print(f"\nEvento: {evento}")
print(f"Fecha: {fecha}")
print(f"Asistentes: {asistentes}")
print(f"Agua necesaria: {agua} litros")
print(f"Carne necesaria: {carne} gramos")
print(f"Salsa necesaria: {salsa} litros")