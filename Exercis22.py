def superposicio(lista1, lista2):
    for elemento in lista1:
        if elemento in lista2:
            return True

    return False

print(superposicio([1, 2, 3], [4, 5, 3]))
print(superposicio([1, 2], [3, 4]))