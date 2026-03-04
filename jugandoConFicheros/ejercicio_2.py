import os

def addRowFile(info,rutaFichero):
    with open(rutaFichero,"a") as f:
        f.write(info)

def addMarioFile(csv,rutaFichero):
    info=""
    for i in range(len(csv) - 1):
        info+=f"{csv[i]},"
    info+=f"{csv[-1]}\n"
    with open(rutaFichero,"a") as f:
        f.write(info)

def createRow():
    try:
        ida=int(input("Introduzca la id del animal\n >> "))
    except ValueError:
        print("Error! introduzca un numero entero no una letra o decimal")
        ida = int(input("Introduzca la id del animal\n >> "))

    nombre=input("Introduzca el nombre del animal\n >> ")
    while nombre.isnumeric():
        print("Error! el nombre no puede ser un numero.")
        nombre = input("Introduzca el nombre del animal\n >> ")

    especie = input("Introduzca el especie del animal\n >> ")
    while especie.isnumeric():
        print("Error! el especie no puede ser un numero.")
        especie = input("Introduzca el especie del animal\n >> ")

    fnaci = input("Introduzca el fecha nacimiento del animal\n >> ")
    while fnaci.isnumeric():
        print("Error! el fecha nacimiento tiene que tener la siguiente secuencia dd-mm-yy.")
        fnaci = input("Introduzca el fecha nacimiento del animal\n >> ")

    sexo = input("Introduzca el sexo del animal\n >> ").lower()
    while not sexo in ["f","m","hembra","macho"]:
        print("Error! el sexo no puede ser un numero o una babosada, puedes poner -> f,m,hembra o macho.")
        sexo = input("Introduzca el sexo del animal\n >> ")

    try:
        pesonum = int(input("Introduzca el peso del animal\n >> "))
    except ValueError:
        print("Error! introduzca un numero entero no una letra o decimal")
        pesonum = int(input("Introduzca el peso del animal\n >> "))
    peso=f"{pesonum}Kg"

    return [ida,nombre,especie,fnaci,sexo,peso]

def existFile(nombre):
    if os.path.exists(nombre):
        print("Ya existe")
    else:
        open(nombre,"x")
        print("se ha creado un archivo nuebo.")
        cero=["id","nombre","especie","fecha nacimiento","sexo","peso"]
        info = ""
        for i in range(len(cero) - 1):
            info += f"{cero[i]},"
        info += f"{cero[-1]}\n"
        with open(ruta, "a") as f:
            f.write(info)

def busca():
    print()


ruta="animelos.csv"

existFile(ruta)
addMarioFile(createRow(),ruta)