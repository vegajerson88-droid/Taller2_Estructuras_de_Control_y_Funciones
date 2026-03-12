# ============================================================
# Ejercicio 1.3 – Validación de correo electrónico
# ============================================================

correo = input("Ingresa tu correo electrónico: ")

# Verifica que el correo tenga '@' y '.' en posiciones lógicas para considerarse válido
arroba = correo.find("@")
punto = correo.find(".", arroba)

# Comprueba que el '@' no esté al inicio y que el '.' aparezca después del '@' con espacio entre ambos
if arroba > 0 and punto > arroba + 1 and punto < len(correo) - 1:
    print("Correo válido.")
else:
    print("Correo inválido. Verifica que contenga '@' y '.' en posiciones correctas.")