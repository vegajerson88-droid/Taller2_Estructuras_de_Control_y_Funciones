# ============================================================
# Ejercicio 2.4 – Sistema de calificaciones con letras
# ============================================================

# Solicita la nota y la valida para asegurar que esté dentro del rango permitido de 0 a 100
while True:
    try:
        nota = float(input("\nIngresa la nota (0–100): "))
        if 0 <= nota <= 100:
            break
        else:
            print("La nota debe estar entre 0 y 100.")
    except ValueError:
        print("Por favor ingresa un número válido.")

# Convierte el valor numérico a su letra correspondiente según los rangos definidos
if nota >= 90:
    letra = "A"
elif nota >= 80:
    letra = "B"
elif nota >= 70:
    letra = "C"
elif nota >= 60:
    letra = "D"
else:
    letra = "F"

print(f"Nota: {nota} → Letra: {letra}")