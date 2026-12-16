def comptar_vocals(palabra):
    palabra = palabra.lower()

    vocales = {
        "a": 0,
        "e": 0,
        "i": 0,
        "o": 0,
        "u": 0
    }

    for letra in palabra:
        if letra in vocales:
            vocales[letra] += 1

    return vocales


print(comptar_vocals("Ratapinyada"))