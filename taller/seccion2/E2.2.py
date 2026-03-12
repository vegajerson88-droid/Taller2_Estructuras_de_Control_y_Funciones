# ============================================================
# Ejercicio 2.2 – Menú de opciones básico
# ============================================================

print("\n--- Menú ---")
print("1) Saludar")
print("2) Despedirse")
print("3) Salir")

opcion = input("Elige una opción: ")

# Ejecuta la acción correspondiente según la opción ingresada por el usuario
if opcion == "1":
    print("¡Hola! ¿Cómo estás?")
elif opcion == "2":
    print("¡Hasta luego! Que tengas un buen día.")
elif opcion == "3":
    print("Saliendo del programa...")
else:
    print("Opción no válida. Elige entre 1, 2 o 3.")