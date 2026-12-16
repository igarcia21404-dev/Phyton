def filtrar_paraules(lista, x):
    resultado = []

    for palabra in lista:
        if len(palabra) > x:
            resultado.append(palabra)

    return resultado

print(filtrar_paraules(["Hola", "Ramis", "IES", "Paraula"], 4))