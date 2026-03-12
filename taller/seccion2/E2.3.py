# ============================================================
# Ejercicio 2.3 – Calculadora con menú mejorado
# ============================================================

# Mantiene la calculadora activa permitiendo múltiples operaciones hasta que el usuario decida salir
while True:
    print("\n--- Calculadora ---")
    print("1) Suma")
    print("2) Resta")
    print("3) Multiplicación")
    print("4) División")
    print("5) Salir")

    opcion = input("Elige una operación: ")

    # Cierra el programa si el usuario elige la opción de salida antes de pedir números
    if opcion == "5":
        print("Saliendo de la calculadora...")
        break

    # Verifica que la opción sea válida antes de solicitar los operandos para evitar entradas innecesarias
    if opcion not in ["1", "2", "3", "4"]:
        print("Opción no válida.")
        continue

    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))

    # Realiza la operación seleccionada y protege contra la división entre cero
    if opcion == "1":
        print(f"Resultado: {a + b}")
    elif opcion == "2":
        print(f"Resultado: {a - b}")
    elif opcion == "3":
        print(f"Resultado: {a * b}")
    elif opcion == "4":
        if b == 0:
            print("Error: no se puede dividir entre cero.")
        else:
            print(f"Resultado: {a / b:.2f}")