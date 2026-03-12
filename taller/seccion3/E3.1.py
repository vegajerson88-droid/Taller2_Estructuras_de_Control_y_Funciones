# ============================================================
# Ejercicio 3.1 – Generador de números pares
# ============================================================

N = int(input("Ingresa un número N: "))

# Recorre todos los números del 1 al N y filtra solo los que son divisibles entre 2
for i in range(1, N + 1):
    if i % 2 == 0:
        print(i)