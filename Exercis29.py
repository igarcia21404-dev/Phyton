def contar_mayusculas(cadena):
    contador = 0

    for letra in cadena:
        if letra.isupper():
            contador += 1

    return contador

print(contar_mayusculas("Hola MUNDO"))
print(contar_mayusculas("Python"))