capital = float(input("Introduce el capital inicial: "))

while capital < 50000 or capital > 800000:
    print("El capital debe estar entre 50000 y 800000.")
    capital = float(input("Introduce el capital inicial: "))

interes = float(input("Introduce el interes (%): "))

while interes < 0.5 or interes > 13:
    print("El interes debe estar entre 0.5 y 13.")
    interes = float(input("Introduce el interes (%): "))

anyos = int(input("Introduce el numero de años: "))

while anyos < 3 or anyos > 40:
    print("Los años deben estar entre 3 y 40.")
    anyos = int(input("Introduce el numero de años: "))

capital_final = capital * (1 + interes / 100) ** anyos

print("Capital final:", round(capital_final, 2), "€")