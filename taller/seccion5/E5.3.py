# ============================================================
# Ejercicio 5.3 – Refactorización de menú de calculadora
# ============================================================

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    # Intercepta el caso de divisor cero antes de ejecutar la operación para retornar un mensaje claro
    if b == 0:
        return "Error: no se puede dividir entre cero."
    return a / b

# Mantiene la calculadora en ejecución invocando la función adecuada según la opción del usuario
while True:
    print("\n--- Calculadora ---")
    print("1) Suma  2) Resta  3) Multiplicación  4) División  5) Salir")
    opcion = input("Elige una opción: ")

    if opcion == "5":
        print("Saliendo...")
        break

    if opcion not in ["1", "2", "3", "4"]:
        print("Opción no válida.")
        continue

    try:
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
    except ValueError:
        print("Entrada inválida.")
        continue

    # Llama a la función correspondiente según la opción elegida y muestra su valor de retorno
    if opcion == "1":
        print(f"Resultado: {sumar(a, b)}")
    elif opcion == "2":
        print(f"Resultado: {restar(a, b)}")
    elif opcion == "3":
        print(f"Resultado: {multiplicar(a, b)}")
    elif opcion == "4":
        print(f"Resultado: {dividir(a, b)}")