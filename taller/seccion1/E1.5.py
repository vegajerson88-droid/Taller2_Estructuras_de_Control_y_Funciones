# ============================================================
# Ejercicio 1.5 – Convertidor de unidades con menú
# ============================================================

print("\n--- Convertidor de unidades ---")
print("1) Celsius → Fahrenheit")
print("2) Kilómetros → Millas")
print("3) Kilogramos → Libras")

opcion = input("Elige una opción (1, 2 o 3): ")

# Aplica la fórmula de conversión correspondiente a la opción elegida y muestra el resultado
if opcion == "1":
    celsius = float(input("Ingresa la temperatura en Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")

elif opcion == "2":
    km = float(input("Ingresa la distancia en kilómetros: "))
    millas = km * 0.621371
    print(f"{km} km = {millas:.2f} millas")

elif opcion == "3":
    kg = float(input("Ingresa el peso en kilogramos: "))
    libras = kg * 2.20462
    print(f"{kg} kg = {libras:.2f} libras")

else:
    print("Opción no válida.")