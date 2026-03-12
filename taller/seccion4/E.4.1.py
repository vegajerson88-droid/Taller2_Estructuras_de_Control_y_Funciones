# ============================================================
# Ejercicio 4.1 – Lista de compras
# ============================================================

lista_compras = []

# Mantiene el menú activo permitiendo gestionar la lista hasta que el usuario decida salir
while True:
    print("\n--- Lista de compras ---")
    print("1) Agregar producto")
    print("2) Eliminar producto")
    print("3) Mostrar lista")
    print("4) Salir")

    opcion = input("Elige una opción: ")

    # Ejecuta la acción correspondiente sobre la lista según lo que el usuario seleccionó
    if opcion == "1":
        producto = input("Nombre del producto: ").strip()
        lista_compras.append(producto)
        print(f"'{producto}' agregado.")

    elif opcion == "2":
        producto = input("Nombre del producto a eliminar: ").strip()
        # Busca el producto antes de eliminarlo para evitar un error si no existe en la lista
        if producto in lista_compras:
            lista_compras.remove(producto)
            print(f"'{producto}' eliminado.")
        else:
            print(f"'{producto}' no está en la lista.")

    elif opcion == "3":
        if not lista_compras:
            print("La lista está vacía.")
        else:
            print("Productos en tu lista:")
            for i, p in enumerate(lista_compras, 1):
                print(f"  {i}. {p}")

    elif opcion == "4":
        print("Saliendo...")
        break
    else:
        print("Opción no válida.")