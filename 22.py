# Programa para calcular calificación de examen en escala 0 a 10

total_preguntas = int(input("Número total de preguntas: "))
correctas = int(input("Número de respuestas correctas: "))

# Escala 0 a 10
calificacion = (correctas / total_preguntas) * 10

print(f"La calificación final es: {calificacion:.2f}")