l=list()
for i in range(10):
    l.append(input("Intro un número; "))
#Sumar tots els elements de la llista
suma = 0
for e in l:
    suma = suma + e
print("La suma de tots els elements de la llista és {}".format(suma))

# A cada element de la llista sumar un número llegit per teclat
k = int(input(" Intro el número: "))
for i in range(len(l)):
    l[i] = l[i] + k
print("La llista amb el número sumat és {}".format(l))
for e in l:
    print(e)