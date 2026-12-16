import random

codigo = ""

for i in range(4):
    codigo += str(random.randint(0, 9))

intentos = 0

while True:
    respuesta = input("Introduce un codigo de 4 cifras: ")

    if len(respuesta) != 4 or not respuesta.isdigit():
        print("El codigo debe tener 4 cifras.")
        continue

    intentos += 1

    acertados = 0
    coinciden = 0

    for i in range(4):
        if respuesta[i] == codigo[i]:
            acertados += 1
        elif respuesta[i] in codigo:
            coinciden += 1

    print("Numeros en posicion correcta:", acertados)
    print("Numeros que coinciden:", coinciden)

    if respuesta == codigo:
        print("Has acertado!")
        print("Intentos:", intentos)
        break