# 🐍 Taller 2: Python — Estructuras de Control y Funciones

Repositorio de ejercicios prácticos desarrollados en **Python**, organizados por secciones temáticas que cubren desde los conceptos más básicos hasta estructuras de datos complejas y un sistema integrador completo. Cada archivo es independiente y autocontenido, pensado para ser ejecutado de forma individual, lo que facilita el estudio progresivo y la revisión de temas específicos sin necesidad de ejecutar el proyecto completo.

---

## 🎯 Objetivo general

El objetivo principal de este proyecto es afianzar los fundamentos de la programación en Python mediante la resolución de ejercicios prácticos y progresivos. Cada sección aborda un conjunto de conceptos clave, y los ejercicios están diseñados para que el aprendiz los entienda, los ejecute y los modifique de acuerdo a sus necesidades de práctica.

A lo largo de las secciones se trabajan temas como la validación de entradas del usuario, el uso correcto de estructuras condicionales, ciclos, funciones, listas y diccionarios, hasta llegar a la construcción de un sistema funcional completo que integra todos los conceptos aprendidos.

---

## ▶️ ¿Cómo ejecutar los archivos?

Todos los archivos son compatibles con **Python 3.x** y no requieren dependencias externas ni instalación de librerías adicionales. Cada archivo puede abrirse y ejecutarse de manera manual, uno por uno, directamente desde la terminal o desde VS Code usando el botón de ejecución. Basta con seleccionar el archivo de la sección que se desea practicar y correrlo de forma independiente.

---

## 📚 Descripción de cada sección

### 🔹 Sección 1 – Entradas y validaciones

Se trabaja la interacción con el usuario mediante `input()` y la validación de datos con `try/except`. Los ejercicios incluyen registro de usuario, calculadora básica con control de errores, validador de correos electrónicos, validador de contraseñas seguras y un convertidor de unidades con menú interactivo.

---

### 🔹 Sección 2 – Condicionales y toma de decisiones

Se profundiza en el uso de `if`, `elif` y `else` para controlar el flujo del programa. Los ejercicios abarcan clasificación de personas por rango de edad, menú de opciones, calculadora con múltiples operaciones, sistema de calificaciones con letras y simulador de descuentos por categoría.

---

### 🔹 Sección 3 – Ciclos y estructuras repetitivas

Se introduce el uso de `for` y `while` para repetir bloques de código de forma controlada. Los ejercicios incluyen generador de números pares, acumulador numérico, búsqueda en listas, tabla de multiplicar interactiva y eliminador de duplicados sin usar conjuntos.

---

### 🔹 Sección 4 – Gestión de listas y diccionarios

Se trabaja con las principales estructuras de datos de Python. Los ejercicios cubren una lista de compras, un directorio de contactos con diccionarios, un gestor de inventario, un analizador estadístico manual y un comparador de dos listas que identifica elementos comunes y únicos.

---

### 🔹 Sección 5 – Creación y uso de funciones

Se aprende a estructurar el código en funciones reutilizables. Los ejercicios incluyen saludos personalizados según hora del día, calculadora de promedios con validación, refactorización de una calculadora por funciones, detector de palíndromos y función recursiva para calcular el factorial.

---

## 🏛️ Mini-Taller Integrador – Sistema de gestión de biblioteca

El archivo del mini-taller es el proyecto central del repositorio. Integra todos los conceptos trabajados en las secciones anteriores en un sistema funcional completo para gestionar el catálogo de una biblioteca, operado desde un menú interactivo en consola.

Cada libro se almacena como un diccionario dentro de una lista, con los campos: `id` autoincremental, `título`, `autor`, `año de publicación` y `estado de disponibilidad`.

### 🔧 Funciones principales

| Función | Descripción |
|---|---|
| `agregar_libro()` | Registra un nuevo libro validando que el año sea numérico y mayor a 1900 |
| `mostrar_libros()` | Muestra todos los libros con formato legible y estado actual |
| `buscar_libro()` | Busca por título o autor con coincidencias parciales |
| `prestar_libro(id)` | Cambia el estado a "Prestado" si el libro está disponible |
| `devolver_libro(id)` | Cambia el estado a "Disponible" cuando el libro es retornado |
| `eliminar_libro(id)` | Elimina un libro solo si no está actualmente prestado |
| `menu_principal()` | Menú interactivo con `while` que orquesta todas las operaciones |

### ⭐ Funciones adicionales

| Función | Descripción |
|---|---|
| `libros_por_autor(autor)` | Lista todos los libros de un autor específico con búsqueda parcial |
| `estadisticas()` | Muestra el total de libros, cuántos están disponibles y cuántos prestados |
| `exportar_a_txt()` | Guarda el catálogo completo en un archivo `biblioteca.txt` |

---

## 💬 Sobre los comentarios en el código

Todos los archivos siguen una convención de comentarios clara y consistente: cada estructura importante (`if`, `while`, `for`, funciones, bloques de lógica compleja) tiene un comentario justo encima que explica en lenguaje natural qué está haciendo ese bloque y por qué es necesario en ese punto del programa. Los comentarios están redactados para ser útiles sin estorbar la lectura del código, haciendo que cualquier persona pueda entender el flujo lógico sin necesidad de ejecutarlo primero.

---

## 🛠️ Requisitos técnicos

- Python 3.8 o superior
- No se requieren librerías externas
- Compatible con Windows, macOS y Linux
- Recomendado: Visual Studio Code con la extensión oficial de Python

---

## ✍️ Autor

**Jerson Jesús Vega Naranjo**.

3406211 – Aprendiz