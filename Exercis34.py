def nums_que_comencen_per(lista, letra):
    contador = 0

    for nombre in lista:
        if nombre.lower().startswith(letra.lower()):
            contador += 1

    return contador


nombres = ["Anna", "Maria", "Antoni", "Pere", "Aina"]

letra = input("Introduce una letra: ")

print(nums_que_comencen_per(nombres, letra))