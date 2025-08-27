# Programa para calcular interés simple y compuesto

capital = float(input("Capital inicial: "))
tasa = float(input("Tasa de interés anual (%): ")) / 100
periodos = int(input("Número de periodos (años): "))

# Interés simple
capital_simple = capital * (1 + tasa * periodos)

# Interés compuesto
capital_compuesto = capital * ((1 + tasa) ** periodos)

print(f"Capital final con interés simple: {capital_simple:.2f}")
print(f"Capital final con interés compuesto: {capital_compuesto:.2f}")