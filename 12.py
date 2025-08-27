 #Programa que saluda mostrando el año probable de nacimiento

nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))

# Calculamos el año de nacimiento
anio_actual = 2025
anio_nacimiento = anio_actual - edad

print(f"Hola {nombre}, probablemente naciste en el año {anio_nacimiento}.")