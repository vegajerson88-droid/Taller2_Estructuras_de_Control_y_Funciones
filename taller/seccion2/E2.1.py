# ============================================================
# Ejercicio 2.1 – Clasificación de edades
# ============================================================

# Solicita la edad y la valida para garantizar que sea un número entero positivo antes de clasificar
while True:
    try:
        edad = int(input("Ingresa tu edad: "))
        if edad < 0:
            print("La edad no puede ser negativa.")
        else:
            break
    except ValueError:
        print("Por favor ingresa un número válido.")

# Determina la categoría de la persona comparando su edad contra los rangos establecidos
if edad <= 12:
    categoria = "niño"
elif edad <= 17:
    categoria = "adolescente"
elif edad <= 64:
    categoria = "adulto"
else:
    categoria = "adulto mayor"

print(f"Con {edad} años, eres clasificado como: {categoria}.")