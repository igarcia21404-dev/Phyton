import random


def intro():
    print("Hay dos talaiots.")
    print("En uno ganas y en el otro pierdes.")


def canviTalaiot():
    talaiot = ""

    while talaiot != "1" and talaiot != "2":
        talaiot = input("Elige el talaiot 1 o 2: ")

    return talaiot


def trobada(eleccion):
    ganador = str(random.randint(1, 2))

    if eleccion == ganador:
        print("Has ganado un punto!")
        return True
    else:
        print("Has perdido.")
        return False


puntos = 0
partidaNova = "si"

while partidaNova == "si" or partidaNova == "s":
    intro()

    nTalaiot = canviTalaiot()

    if trobada(nTalaiot):
        puntos += 1
    else:
        break

    partidaNova = input("Quieres volver a jugar? ")

print("Puntos conseguidos:", puntos)