# ============================================================
# Ejercicio 5.2 – Calculadora de promedios
# ============================================================

def calcular_promedio(lista):
    # Detiene la función de inmediato si la lista no tiene elementos para evitar división entre cero
    if not lista:
        return None
    return sum(lista) / len(lista)

entrada = input("\nIngresa números separados por comas: ")

# Convierte la cadena de texto en una lista de números flotantes para pasarla a la función
try:
    numeros = [float(n.strip()) for n in entrada.split(",")]
    resultado = calcular_promedio(numeros)

    if resultado is None:
        print("La lista está vacía, no se puede calcular el promedio.")
    else:
        print(f"Promedio: {resultado:.2f}")

except ValueError:
    print("Error: ingresa solo números separados por comas.")