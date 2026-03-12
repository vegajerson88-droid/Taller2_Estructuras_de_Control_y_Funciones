# ============================================================
# Ejercicio 5.1 – Generador de saludos personalizados
# ============================================================

def saludar(nombre, hora):
    # Determina el saludo apropiado comparando la hora del día contra los rangos definidos
    if 5 <= hora <= 12:
        momento = "buenos días"
    elif 13 <= hora <= 19:
        momento = "buenas tardes"
    else:
        momento = "buenas noches"
    return f"¡Hola {nombre}, {momento}!"

# Valida que la hora ingresada esté dentro del rango válido antes de llamar a la función
while True:
    try:
        hora = int(input("Ingresa la hora actual (0–23): "))
        if 0 <= hora <= 23:
            break
        else:
            print("La hora debe estar entre 0 y 23.")
    except ValueError:
        print("Por favor ingresa un número entero.")

nombre = input("Ingresa tu nombre: ")
print(saludar(nombre, hora))