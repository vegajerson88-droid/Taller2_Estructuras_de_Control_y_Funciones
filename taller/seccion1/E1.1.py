# ============================================================
# Ejercicio 1.1 – Registro de usuario
# ============================================================

nombre = input("Ingresa tu nombre: ")
ciudad = input("Ingresa tu ciudad: ")

# Solicita la edad y la valida asegurándose de que sea un número entero positivo antes de continuar
while True:
    try:
        edad = int(input("Ingresa tu edad: "))
        if edad <= 0:
            print("La edad debe ser un número positivo.")
        else:
            break
    except ValueError:
        print("Por favor ingresa un número válido.")

print(f"Hola {nombre}, tienes {edad} años y vives en {ciudad}.")