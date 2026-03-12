# ============================================================
# Ejercicio 1.4 – Validador de contraseña segura
# ============================================================

contrasena = input("Ingresa una contraseña: ")
errores = []

# Revisa cada criterio de seguridad por separado y acumula los que no se cumplen para informarlos
if len(contrasena) < 8:
    errores.append("- Debe tener al menos 8 caracteres.")

tiene_mayuscula = False
tiene_numero = False
tiene_especial = False
especiales = "!@#$%^&*"

# Recorre la contraseña caracter por caracter clasificando cada uno según su tipo
for c in contrasena:
    if c.isupper():
        tiene_mayuscula = True
    if c.isdigit():
        tiene_numero = True
    if c in especiales:
        tiene_especial = True

if not tiene_mayuscula:
    errores.append("- Debe contener al menos una letra mayúscula.")
if not tiene_numero:
    errores.append("- Debe contener al menos un número.")
if not tiene_especial:
    errores.append("- Debe contener al menos un carácter especial (!@#$%^&*).")

# Muestra el resultado final indicando si la contraseña es segura o listando los criterios fallidos
if not errores:
    print("Contraseña segura.")
else:
    print("Contraseña insegura. Criterios no cumplidos:")
    for error in errores:
        print(error)