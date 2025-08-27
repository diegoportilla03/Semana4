# Programa que realiza varias operaciones matemáticas

a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))

print(f"Suma: {a + b}")
print(f"Resta: {a - b}")
print(f"Multiplicación: {a * b}")
print(f"División: {a / b if b != 0 else 'No se puede dividir entre 0'}")
print(f"Potenciación: {a ** b}")
print(f"Raíz cuadrada del primero: {a ** 0.5}")
print(f"Módulo (residuo de a/b): {a % b}")