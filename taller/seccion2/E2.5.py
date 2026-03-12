# ============================================================
# Ejercicio 2.5 – Simulador de descuentos por categoría
# ============================================================

precio = float(input("\nIngresa el precio del producto: $"))
categoria = input("Ingresa la categoría del producto (A, B o C): ").upper()

# Asigna el porcentaje de descuento según la categoría ingresada, o cero si no aplica ninguna
if categoria == "A":
    descuento = 0.20
elif categoria == "B":
    descuento = 0.15
elif categoria == "C":
    descuento = 0.10
else:
    descuento = 0.0

ahorro = precio * descuento
total = precio - ahorro

# Muestra el resumen del precio final diferenciando si hubo descuento aplicado o no
if descuento > 0:
    print(f"Categoría {categoria}: {int(descuento * 100)}% de descuento")
    print(f"Ahorro:        ${ahorro:.2f}")
    print(f"Total a pagar: ${total:.2f}")
else:
    print("Categoría no reconocida. No se aplica descuento.")
    print(f"Total a pagar: ${precio:.2f}")