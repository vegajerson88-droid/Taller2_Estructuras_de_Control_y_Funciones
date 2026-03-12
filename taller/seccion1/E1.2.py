# ============================================================
# Ejercicio 1.2 – Calculadora básica
# ============================================================

# Convierte las entradas del usuario a números reales para poder operar con ellos
a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))
operacion = input("Ingresa la operación (+, -, *, /): ")

# Ejecuta la operación correspondiente según el símbolo ingresado y controla la división entre cero
if operacion == "+":
    print(f"Resultado: {a + b}")
elif operacion == "-":
    print(f"Resultado: {a - b}")
elif operacion == "*":
    print(f"Resultado: {a * b}")
elif operacion == "/":
    if b == 0:
        print("Error: no se puede dividir entre cero.")
    else:
        print(f"Resultado: {a / b}")
else:
    print("Operación no válida.")