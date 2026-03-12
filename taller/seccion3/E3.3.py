# ============================================================
# Ejercicio 3.3 – Búsqueda en lista de nombres
# ============================================================

nombres = ["Ana", "Luis", "María", "Carlos", "Sofía"]
buscar = input("Ingresa un nombre a buscar: ")

# Recorre la lista comparando cada elemento con el nombre buscado para encontrar su posición
encontrado = False
for i in range(len(nombres)):
    if nombres[i].lower() == buscar.lower():
        print(f"'{buscar}' encontrado en la posición {i}")
        encontrado = True
        break

# Informa al usuario si después de revisar toda la lista el nombre no apareció
if not encontrado:
    print(f"'{buscar}' no está en la lista.")