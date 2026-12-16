sortir=False
while (not sortir):
    try:
        num=int(input("Introdueix un número enter: "))
        sortir=True
    except ValueError:
        print("Has d'introduir un número enter.")   