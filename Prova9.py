l = ["H", "o", "l", "a"]
print("".join (l))
sumap, sumas = 0
for i,e in enumerate(y):
    if e%2==0:
        suma =suma +e
    else:
        sumap=sumap+e
print("la suma dels parells és {} i dels senars és {}".format(sumap, sumas))
y.remove(sumap)
if sumap in y:
    y.remove(sumap)

print(y)