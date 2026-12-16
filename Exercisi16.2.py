def gran (x,y,z):
    if x>y and x>z:
        return x
    elif y>x and y>z:
        return y
    else:
        return z
#Programa principal
a = int(input("Introdueixi el primer número: "))
b = int(input("Introdueix el segon numero: "))
c = int(input("Introdueix el tercer numero: "))
print("El major {} i {} és {}".format (a, b, gran (a,b,c)))