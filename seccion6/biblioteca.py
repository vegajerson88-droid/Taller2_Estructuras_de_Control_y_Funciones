# ============================================================
# MINI-TALLER INTEGRADOR – Sistema de gestión de biblioteca
# ============================================================

biblioteca = []
contador_id = 1


# ============================================================
# Funciones principales
# ============================================================

def agregar_libro():
    global contador_id

    titulo = input("Título del libro: ").strip()
    autor  = input("Autor: ").strip()

    # Valida que el año sea numérico y posterior a 1900 antes de registrar el libro
    while True:
        try:
            anio = int(input("Año de publicación: "))
            if anio > 1900:
                break
            else:
                print("El año debe ser mayor a 1900.")
        except ValueError:
            print("Por favor ingresa un número válido.")

    libro = {
        "id":           contador_id,
        "titulo":       titulo,
        "autor":        autor,
        "anio":         anio,
        "disponible":   True
    }

    biblioteca.append(libro)
    print(f"Libro '{titulo}' registrado con ID {contador_id}.")
    contador_id += 1


def mostrar_libros():
    # Informa al usuario si el catálogo está vacío en lugar de mostrar una tabla en blanco
    if not biblioteca:
        print("No hay libros registrados.")
        return

    print("\n--- Catálogo de la biblioteca ---")
    for libro in biblioteca:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]")


def buscar_libro():
    termino = input("Ingresa título o autor a buscar: ").strip().lower()
    resultados = []

    # Recorre el catálogo buscando coincidencias parciales tanto en título como en autor
    for libro in biblioteca:
        if termino in libro["titulo"].lower() or termino in libro["autor"].lower():
            resultados.append(libro)

    if not resultados:
        print("No se encontraron coincidencias.")
    else:
        print(f"\nSe encontraron {len(resultados)} resultado(s):")
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]")


def buscar_por_id(id_buscado):
    # Recorre la lista para localizar y retornar el diccionario cuyo id coincida con el buscado
    for libro in biblioteca:
        if libro["id"] == id_buscado:
            return libro
    return None


def prestar_libro(id_libro):
    libro = buscar_por_id(id_libro)

    # Verifica existencia y disponibilidad antes de cambiar el estado del libro a prestado
    if libro is None:
        print(f"No existe un libro con ID {id_libro}.")
    elif not libro["disponible"]:
        print(f"'{libro['titulo']}' ya está prestado.")
    else:
        libro["disponible"] = False
        print(f"'{libro['titulo']}' prestado exitosamente.")


def devolver_libro(id_libro):
    libro = buscar_por_id(id_libro)

    # Comprueba que el libro exista y esté efectivamente prestado antes de marcarlo como disponible
    if libro is None:
        print(f"No existe un libro con ID {id_libro}.")
    elif libro["disponible"]:
        print(f"'{libro['titulo']}' ya estaba disponible, no estaba prestado.")
    else:
        libro["disponible"] = True
        print(f"'{libro['titulo']}' devuelto exitosamente.")


def eliminar_libro(id_libro):
    libro = buscar_por_id(id_libro)

    # Impide eliminar un libro que esté actualmente prestado para evitar inconsistencias en el sistema
    if libro is None:
        print(f"No existe un libro con ID {id_libro}.")
    elif not libro["disponible"]:
        print(f"No se puede eliminar '{libro['titulo']}' porque está prestado actualmente.")
    else:
        biblioteca.remove(libro)
        print(f"'{libro['titulo']}' eliminado del catálogo.")


# ============================================================
# Funciones adicionales desafiantes
# ============================================================

def libros_por_autor(autor):
    termino = autor.strip().lower()
    resultados = []

    # Filtra los libros cuyo campo autor contenga el nombre buscado, aceptando coincidencias parciales
    for libro in biblioteca:
        if termino in libro["autor"].lower():
            resultados.append(libro)

    if not resultados:
        print(f"No se encontraron libros del autor '{autor}'.")
    else:
        print(f"\nLibros de '{autor}':")
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"  ID: {libro['id']} - '{libro['titulo']}' ({libro['anio']}) [{estado}]")


def estadisticas():
    total      = len(biblioteca)
    prestados  = 0
    disponibles = 0

    # Contabiliza los libros disponibles y prestados recorriendo todo el catálogo una sola vez
    for libro in biblioteca:
        if libro["disponible"]:
            disponibles += 1
        else:
            prestados += 1

    print("\n--- Estadísticas del sistema ---")
    print(f"Total de libros registrados: {total}")
    print(f"Libros disponibles:          {disponibles}")
    print(f"Libros prestados:            {prestados}")


def exportar_a_txt():
    # Escribe todos los libros del catálogo en un archivo de texto plano con formato legible
    with open("biblioteca.txt", "w", encoding="utf-8") as archivo:
        archivo.write("=== Catálogo de la biblioteca ===\n\n")
        if not biblioteca:
            archivo.write("No hay libros registrados.\n")
        else:
            for libro in biblioteca:
                estado = "Disponible" if libro["disponible"] else "Prestado"
                linea = (f"ID: {libro['id']} - '{libro['titulo']}' "
                        f"({libro['autor']}, {libro['anio']}) [{estado}]\n")
                archivo.write(linea)
        archivo.write(f"\nTotal: {len(biblioteca)} libro(s).\n")

    print("Catálogo exportado exitosamente a 'biblioteca.txt'.")


# ============================================================
# Menú principal
# ============================================================

def menu_principal():
    # Mantiene el sistema activo mostrando el menú repetidamente hasta que el usuario elija salir
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║    SISTEMA DE BIBLIOTECA         ║")
        print("╠══════════════════════════════════╣")
        print("║  1) Agregar libro                ║")
        print("║  2) Mostrar todos los libros     ║")
        print("║  3) Buscar libro                 ║")
        print("║  4) Prestar libro                ║")
        print("║  5) Devolver libro               ║")
        print("║  6) Eliminar libro               ║")
        print("║  7) Libros por autor             ║")
        print("║  8) Estadísticas                 ║")
        print("║  9) Exportar a TXT               ║")
        print("║  0) Salir                        ║")
        print("╚══════════════════════════════════╝")

        opcion = input("Selecciona una opción: ").strip()

        # Redirige la ejecución a la función correspondiente según la opción ingresada por el usuario
        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            mostrar_libros()
        elif opcion == "3":
            buscar_libro()
        elif opcion == "4":
            try:
                id_libro = int(input("ID del libro a prestar: "))
                prestar_libro(id_libro)
            except ValueError:
                print("ID inválido.")
        elif opcion == "5":
            try:
                id_libro = int(input("ID del libro a devolver: "))
                devolver_libro(id_libro)
            except ValueError:
                print("ID inválido.")
        elif opcion == "6":
            try:
                id_libro = int(input("ID del libro a eliminar: "))
                eliminar_libro(id_libro)
            except ValueError:
                print("ID inválido.")
        elif opcion == "7":
            autor = input("Nombre del autor: ")
            libros_por_autor(autor)
        elif opcion == "8":
            estadisticas()
        elif opcion == "9":
            exportar_a_txt()
        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Elige entre 0 y 9.")


# Punto de entrada del programa, inicia el menú principal
menu_principal()