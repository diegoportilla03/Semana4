# Programa para calcular beneficio

precio_venta = float(input("Precio de venta por pieza: "))
cantidad = int(input("Cantidad vendida: "))
costo_fijo = float(input("Costo fijo: "))
costo_variable = float(input("Costo variable por pieza: "))

# Ingreso total
ingreso = precio_venta * cantidad

# Costo total
costo_total = costo_fijo + (costo_variable * cantidad)

# Beneficio
beneficio = ingreso - costo_total

print(f"El beneficio total es de {beneficio} pesos")