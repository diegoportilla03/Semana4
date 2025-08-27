# Programa para calcular salario semanal con horas extra

horas_extra = int(input("Ingresa la cantidad de horas extra trabajadas: "))

# Pago por horas normales (40 horas)
pago_normal = 40 * 63

# Pago por horas extra
pago_extra = horas_extra * 80

# Salario total
salario_total = pago_normal + pago_extra

print(f"El salario semanal total es de {salario_total} pesos")