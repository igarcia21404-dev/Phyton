list()
y=[1,2,3,4,5,6,7,8]
r=[1, 3, 2, 4, 8, 4, 3, 2, 16, 12, 13, 7]

repetits = []
for element in r:
    if r.count(element) > 1 and element not in repetits:
        repetits.append(element)

print(r)
print(repetits)

