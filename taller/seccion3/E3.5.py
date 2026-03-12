# ============================================================
# Ejercicio 3.5 – Eliminador de duplicados en lista
# ============================================================

numeros = []

# Solicita 10 números al usuario uno por uno y los almacena en la lista principal
for i in range(10):
    n = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(n)

sin_duplicados = []

# Revisa cada número y lo agrega a la lista auxiliar solo si todavía no ha aparecido antes
for num in numeros:
    if num not in sin_duplicados:
        sin_duplicados.append(num)

print(f"Lista original:       {numeros}")
print(f"Sin duplicados:       {sin_duplicados}")