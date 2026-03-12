# ============================================================
# Ejercicio 5.4 – Detector de palíndromos
# ============================================================

def es_palindromo(texto):
    caracteres_validos = []

    # Filtra el texto conservando solo letras y números, ignorando espacios y puntuación
    for c in texto:
        if c.isalnum():
            caracteres_validos.append(c.lower())

    # Compara la lista filtrada con su versión invertida para determinar si es palíndromo
    return caracteres_validos == caracteres_validos[::-1]

texto = input("\nIngresa una palabra o frase: ")

if es_palindromo(texto):
    print(f"'{texto}' SÍ es un palíndromo.")
else:
    print(f"'{texto}' NO es un palíndromo.")