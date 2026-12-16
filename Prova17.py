n = int(input(''))

# 2. Llegir n paraules
l = list()

for _ in range(n):
    l.append(input(''))

# 3. Calcular la longitud de cada paraula i imprimir-les en paral·lel
ll = list()

for e in l:
    aux = len(e)
    ll.append(aux)
    print("La paraula {} té una longitud de {}".format(e, aux))

# 4. Calcular quants són senars i quants parells
nparells, nsenars = 0, 0

for e in ll:
    if e % 2 == 0:
        nparells = nparells + 1
    else:
        nsenars = nsenars + 1

print("Hi ha {} parells i {} senars".format(nparells, nsenars))

# 5. Calcular quines paraules tenen la vocal 'a' i imprimir-les
for e in l:
    if 'a' in e or 'A' in e or 'à' in e or 'á' in e or 'À' in e or 'Á' in e:
        print(e)

# 6. Calcular si hi ha qualque paraula repetida i imprimir-les
c = set(l)

if len(l) == len(c):
    print("No hi ha cap paraula repetida")
else:
    lr = list()

    for e in l:
        if l.count(e) > 1 and e not in lr:
            lr.append(e)

    print(lr)