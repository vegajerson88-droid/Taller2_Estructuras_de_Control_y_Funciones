# ============================================================
# Ejercicio 4.3 – Gestor de inventario
# ============================================================

inventario = [
    {"nombre": "Manzana",  "precio": 1.50, "stock": 100},
    {"nombre": "Leche",    "precio": 2.30, "stock": 50},
    {"nombre": "Pan",      "precio": 0.90, "stock": 75},
]

# Mantiene el gestor activo para consultar y modificar el inventario repetidamente
while True:
    print("\n--- Gestor de inventario ---")
    print("1) Mostrar inventario")
    print("2) Actualizar precio")
    print("3) Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        print(f"{'Producto':<12} {'Precio':>8} {'Stock':>7}")
        print("-" * 30)
        # Recorre la lista de diccionarios para mostrar los datos de cada producto en columnas
        for producto in inventario:
            print(f"{producto['nombre']:<12} ${producto['precio']:>7.2f} {producto['stock']:>7}")

    elif opcion == "2":
        buscar = input("Nombre del producto a actualizar: ").strip()
        encontrado = False

        # Busca el producto en la lista comparando nombres para localizar el diccionario a modificar
        for producto in inventario:
            if producto["nombre"].lower() == buscar.lower():
                try:
                    nuevo_precio = float(input(f"Nuevo precio para '{producto['nombre']}': $"))
                    producto["precio"] = nuevo_precio
                    print("Precio actualizado correctamente.")
                except ValueError:
                    print("Precio inválido.")
                encontrado = True
                break

        if not encontrado:
            print(f"'{buscar}' no encontrado en el inventario.")

    elif opcion == "3":
        print("Saliendo...")
        break
    else:
        print("Opción no válida.")