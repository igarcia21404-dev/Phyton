anyo_actual = int(input("Introduce el año actual: "))

personas = []

for i in range(4):
    nombre = input("Introduce el nombre: ")
    nacimiento = int(input("Introduce el año de nacimiento: "))
    edad = anyo_actual - nacimiento

    personas.append([nombre, nacimiento, edad])

print("Nombre\t\tNacimiento\tEdad")

for persona in personas:
    print(persona[0], "\t\t", persona[1], "\t\t", persona[2])