# ============================================================
# Ejercicio 3.4 – Tabla de multiplicar interactiva
# ============================================================

# Repite el proceso de mostrar tablas mientras el usuario quiera continuar
while True:
    num = int(input("¿De qué número deseas la tabla de multiplicar? "))

    # Genera los 10 productos del número ingresado multiplicándolo por cada valor del 1 al 10
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

    continuar = input("¿Deseas ver otra tabla? (s/n): ")

    # Evalúa la respuesta del usuario para decidir si salir del ciclo o pedir otra tabla
    if continuar.lower() != "s":
        print("¡Hasta luego!")
        break