import os

def mostraArrayBi(tabla):
    for fila in tabla:
        print(fila)

def existeElFichero(archivo):
    if os.path.exists(archivo):
        print(f"El archivo {archivo} ya existe.")
    else:
        print(f"El archivo {archivo} no existe que prosede ?")


def separaLaInfo(archivo):
    separado=[]
    with open(archivo,"r") as file:
        linea=file.readline()
        while linea!="":
            separado.append(linea.split(";"))
            linea=file.readline()

    return separado



def mostrarInfoAnimalesCSVMejor(info,categorias,filas):

    numsCol = []
    tusCSVs=[]
    nuevoCSV=""
    for i in range(len(info)):
       for j in range(len(info)):
           if info[i][j] in categorias:
               numsCol.append(j)

    for fil in range(len(info)):
       for col in range(len(info)):
           if fil in filas and col in numsCol:
               nuevoCSV+=info[fil][col]+";"

               tusCSVs.append([nuevoCSV]) # falta separar los CSV


    print(tusCSVs)



categorias=[]
filas=[]
infoCSV=separaLaInfo("animalesCSV")
salir=False
print(infoCSV[0])

while not salir:
    guarda=input("Que categorias te interesan (escribe salir para dejar de escribir) ?\n >> ").lower()
    categorias.append(guarda)
    if guarda=="salir":
        salir=True
        categorias.pop()

for i in range(len(infoCSV)):
    if i!=0:
        print(infoCSV[i])

while salir:
    fila=int(input("De que fila quieres la informacion? (para salir introduce -33)\n >> "))
    filas.append((fila-1))
    if fila==-33:
        salir=False
        filas.pop()



mostrarInfoAnimalesCSVMejor(infoCSV,categorias,filas)

