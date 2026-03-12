# ============================================================
# Ejercicio 4.4 – Analizador estadístico
# ============================================================

entrada = input("\nIngresa números separados por comas: ")

# Convierte la cadena de texto en una lista de números reales separando por comas
try:
    numeros = [float(n.strip()) for n in entrada.split(",")]

    # Recorre la lista completa una vez para calcular todos los estadísticos de forma manual
    total = 0
    maximo = numeros[0]
    minimo = numeros[0]

    for n in numeros:
        total += n
        if n > maximo:
            maximo = n
        if n < minimo:
            minimo = n

    promedio = total / len(numeros)

    print(f"Cantidad de números: {len(numeros)}")
    print(f"Suma:     {total:.2f}")
    print(f"Máximo:   {maximo:.2f}")
    print(f"Mínimo:   {minimo:.2f}")
    print(f"Promedio: {promedio:.2f}")

except ValueError:
    print("Error: asegúrate de ingresar solo números separados por comas.")