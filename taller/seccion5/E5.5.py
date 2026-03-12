# ============================================================
# Ejercicio 5.5 – Factorial recursivo
# ============================================================

def factorial(n):
    # Rechaza números negativos antes de operar ya que el factorial no está definido para ellos
    if n < 0:
        return "Error: el factorial no existe para números negativos."

    # Caso base: el factorial de 0 y 1 es 1, lo que detiene la recursión
    if n == 0 or n == 1:
        return 1

    # Llama a la misma función reduciendo n en 1 en cada nivel hasta alcanzar el caso base
    return n * factorial(n - 1)

try:
    n = int(input("\nIngresa un número para calcular su factorial: "))
    print(f"{n}! = {factorial(n)}")
except ValueError:
    print("Por favor ingresa un número entero.")