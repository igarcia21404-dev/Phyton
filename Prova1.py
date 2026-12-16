def menu():
   
    print("""
    Menu principal:
    2. Resta
    1. Suma
    3. Multiplicació 
    4. Divisió
    """)
    opcio = int(input("Indiqui el número de la funció que vol executar: "))
    return opcio

# Programa principal

op =menu()
match(op):
    case 1:
        print("Operacions de suma: ")
        x = int(input("Indiqui el primer número: "))
        y = int(input("Indiqui el segon número: "))
        print("La suma de {} i {} és: {}".format(x,y,x+y))
    case 2: 
        print("Operacions de resta: ")
        x = int(input("Indiqui el primer número: "))
        y = int(input("Indiqui el segon número: "))
        print("La resta de {} i {} és: {}".format(x,y,x-y))
    case 3:
        print("Operacions de multiplicació: ")
        x = int(input("Indiqui el primer número: "))
        y = int(input("Indiqui el segon número: "))
        print("La multiplicació de {} i {} és: {}".format(x,y,x*y))
    case 4:
        print("Operacions de divisió: ")
        x = int(input("Indiqui el primer número: "))
        y = int(input("Indiqui el segon número: "))
        print("La divisió de {} i {} és: {}".format(x,y,x/y))
    case _:
        print("En qualsevol altre cas")