# ============================================================
# Ejercicio 3.2 – Acumulador numérico
# ============================================================

suma = 0

# Sigue pidiendo números al usuario y acumulándolos hasta que ingrese 0 para detenerse
while True:
    numero = int(input("Ingresa un número (0 para terminar): "))
    if numero == 0:
        break
    suma += numero

print(f"Suma total: {suma}")