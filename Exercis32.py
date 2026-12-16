def mostrar_majors_que(tupla, numero):
    for valor in tupla:
        if valor > numero:
            print(valor)


numeros = []

cantidad = int(input("Cuantos numeros quieres introducir? "))

for i in range(cantidad):
    numero = int(input("Introduce un numero: "))
    numeros.append(numero)

tupla = tuple(numeros)

mostrar_majors_que(tupla, 18)