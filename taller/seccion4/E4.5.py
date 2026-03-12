# ============================================================
# Ejercicio 4.5 – Comparador avanzado de listas
# ============================================================

entrada1 = input("\nIngresa la primera lista (valores separados por comas): ")
entrada2 = input("Ingresa la segunda lista (valores separados por comas): ")

# Convierte ambas entradas de texto en listas limpias de valores para poder compararlas
lista1 = [x.strip() for x in entrada1.split(",")]
lista2 = [x.strip() for x in entrada2.split(",")]

comunes    = []
solo_l1    = []
solo_l2    = []

# Recorre la primera lista verificando si cada elemento aparece también en la segunda
for elemento in lista1:
    if elemento in lista2:
        if elemento not in comunes:
            comunes.append(elemento)
    else:
        if elemento not in solo_l1:
            solo_l1.append(elemento)

# Recorre la segunda lista para encontrar los elementos que no están presentes en la primera
for elemento in lista2:
    if elemento not in lista1:
        if elemento not in solo_l2:
            solo_l2.append(elemento)

print(f"\nElementos comunes:          {comunes}")
print(f"Únicos de la primera lista: {solo_l1}")
print(f"Únicos de la segunda lista: {solo_l2}")