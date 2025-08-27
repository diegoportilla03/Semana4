# Ejercicio 23 - Comparaciones de dos números

# Pedimos dos números al usuario
a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))

print("\nResultados de las comparaciones:")
print(f"{a} == {b} → {a == b}")   # Igual
print(f"{a} != {b} → {a != b}")   # Diferente
print(f"{a} > {b}  → {a > b}")    # Mayor
print(f"{a} < {b}  → {a < b}")    # Menor
print(f"{a} >= {b} → {a >= b}")   # Mayor o igual
print(f"{a} <= {b} → {a <= b}")   # Menor o igual