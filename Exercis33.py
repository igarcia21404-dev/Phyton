def nums_que_comencen_per(lista):
    contador = 0

    for nombre in lista:
        if nombre.lower().startswith("a"):
            contador += 1

    return contador


nombres = ["Anna", "Maria", "Antoni", "Pere", "Aina"]

print(nums_que_comencen_per(nombres))