def es_de_traspas(anyo):
    if anyo % 400 == 0:
        return True
    elif anyo % 100 == 0:
        return False
    elif anyo % 4 == 0:
        return True
    else:
        return False


anyo = int(input("Introduce un año: "))

if es_de_traspas(anyo):
    print("Es un año bisiesto")
else:
    print("No es un año bisiesto")