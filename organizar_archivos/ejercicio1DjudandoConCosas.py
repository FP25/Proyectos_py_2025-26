import shutil,os

"""Vas a crear un programa en Python que gestione archivos y carpetas para una supuesta aplicación de respaldo.
El programa debe hacer lo siguiente:

1. Comprobar si existe un directorio llamado Origen.
2. Si no existe, crearlo y generar dentro varios archivos de texto.
3. Leer el contenido de los archivos usando open().
Comprobar:
    . Si el nombre del archivo termina en .txt usando endswith()
    . Si una palabra clave (por ejemplo "backup") está contenida en el texto usando la cláusula in
    . Copiar archivos válidos a un directorio Respaldo usando shutil.copy

    . Copiar todo el directorio Respaldo a RespaldoTotal usando shutil.copytree

    . Cambia el nombre del archivo que contiene backup a importante.txt
    . Elimina los archivos no válidos con os.unlink"""


def leerDentroDlArchivo(archivo):
    info = []
    with open(f"origen/{archivo}", "r") as fl:
        for linea in fl:
            info.append(linea)
    return info


ruta = "C:\\Users\\Usuario\\Pictures"
os.chdir(ruta)

if not os.path.exists(ruta + "\\origen"):
    os.mkdir("origen")
    for i in range(5):
        if i + 1 == 3:
            with open(f"origen/cosa{i + 1}.txt", "w+") as f:
                f.write("backup de la carpeta calculadora.")
        else:
            with open(f"origen/cosa{i + 1}.txt", "w+") as f:
                f.write("Hola papa, si.")
    open("origen/cosa_sola", "x")
    with open(f"origen/cosa_sola", "a") as f:
        f.write("Marginado.")
    os.mkdir("respaldo1")
    # para que lo haga todo de una
    elementosDlaCarpeta = os.listdir(ruta + "\\origen")
    for i in range(len(elementosDlaCarpeta)):
        cosaTemporal = leerDentroDlArchivo(elementosDlaCarpeta[i])
        if elementosDlaCarpeta[i].endswith(".txt"):
            shutil.copy(f"origen/{elementosDlaCarpeta[i]}", ruta + "\\respaldo1")
        else:
            os.unlink(ruta + "\\origen\\" + elementosDlaCarpeta[i])
        if 'backup' in cosaTemporal[0]:
            shutil.move(f"origen/{elementosDlaCarpeta[i]}", "origen/importante.txt")
            shutil.copy("origen/importante.txt", ruta + "\\respaldo1")

    shutil.copytree("respaldo1", "C:\\Users\\Usuario\\Desktop\\RespaldoTotal")

    print("fin de una")

else:
    # mientras iba haciendolo poco a poco
    elementosDlaCarpeta = os.listdir(ruta + "\\origen")
    for i in range(len(elementosDlaCarpeta)):
        cosaTemporal = leerDentroDlArchivo(elementosDlaCarpeta[i])
        if elementosDlaCarpeta[i].endswith(".txt"):
            shutil.copy(f"origen/{elementosDlaCarpeta[i]}", ruta + "\\respaldo1")
        else:
            os.unlink(ruta + "\\origen\\" + elementosDlaCarpeta[i])
        if 'backup' in cosaTemporal[0]:
            shutil.move(f"origen/{elementosDlaCarpeta[i]}", "origen/importante.txt")
            shutil.copy("origen/importante.txt", ruta + "\\respaldo1")
    shutil.copytree("respaldo1", "C:\\Users\\Usuario\\Desktop\\RespaldoTotal")
    print("fin ")