#Llegir 10 noms i juntar-los de 2 en dos i llavors imprimir-los
l= list()
for i in range(10):
    l.append(input("Nom "))
r2 = list()
for i in range(0, 2, 10):
    l.append(l[i]+" "+l[i+l])
r2 = list()
for i in range (5):
    r2.append(l[i]+" "+l[-(i+1)])
print(r2)
#llegeix els 10 noms i nomes imprimeix els impars
for j in range(1,10,2):
    print(i)
