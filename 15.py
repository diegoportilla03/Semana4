# Programa para calcular precio con IVA

producto = input("Nombre del producto: ")
precio = float(input("Precio sin IVA: "))

# IVA del 16%
precio_con_iva = precio * 1.16

print(f"El producto '{producto}' tiene un precio con IVA de {precio_con_iva:.2f} pesos.")