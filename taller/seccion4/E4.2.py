# ============================================================
# Ejercicio 4.2 – Directorio de contactos
# ============================================================

contactos = {}

# Mantiene el directorio activo para realizar múltiples operaciones sobre los contactos
while True:
    print("\n--- Directorio de contactos ---")
    print("1) Agregar contacto")
    print("2) Buscar contacto")
    print("3) Eliminar contacto")
    print("4) Mostrar todos")
    print("5) Salir")

    opcion = input("Elige una opción: ")

    # Realiza la operación sobre el diccionario de contactos según la opción elegida
    if opcion == "1":
        nombre = input("Nombre: ").strip()
        telefono = input("Teléfono: ").strip()
        contactos[nombre] = telefono
        print(f"Contacto '{nombre}' agregado.")

    elif opcion == "2":
        nombre = input("Nombre a buscar: ").strip()
        # Verifica si la clave existe en el diccionario antes de intentar acceder a su valor
        if nombre in contactos:
            print(f"{nombre}: {contactos[nombre]}")
        else:
            print(f"'{nombre}' no encontrado.")

    elif opcion == "3":
        nombre = input("Nombre a eliminar: ").strip()
        if nombre in contactos:
            del contactos[nombre]
            print(f"'{nombre}' eliminado.")
        else:
            print(f"'{nombre}' no encontrado.")

    elif opcion == "4":
        if not contactos:
            print("El directorio está vacío.")
        else:
            print("Contactos:")
            for nombre, tel in contactos.items():
                print(f"  {nombre}: {tel}")

    elif opcion == "5":
        print("Saliendo...")
        break
    else:
        print("Opción no válida.")