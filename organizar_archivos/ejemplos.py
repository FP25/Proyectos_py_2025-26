import shutil, os

'''os.chdir("C:\\Users\\Usuario\\Documents")
print(os.listdir())
if "ejemplo.txt" in os.listdir():
    print("Esta tu vaina nene.")
else:
    print("Pana primerro tienes q crear lo que quieras copiear.")'''

# os.chdir() # define donde se van a crear las cosas
# shutil.copy("ejemplo.txt","C:\\Users\\Usuario\\Desktop") # Copia archivos
# shutil.copytree("jajac","C:\\Users\\Usuario\\Desktop//jajac") # Copia carpetas
# shutil.move(cosa,lugar) Mueve las cosas de lugar
# os.mkdir(nombreCarpeta) Crea carpeta
# os.unlink() Borra ficheros
# os.rmdir() Borra carpetas vacias
# shutil.rmtree() Borra carpetas con cosas de forma recursiva


'''
ruta="C:\\Users\\Usuario\\Pictures"
lugar="C:\\Users\\Usuario\\Desktop"

os.chdir(ruta)
os.mkdir("mamahuebvo")
open("mamahuebvo/nuebo_archivo.txt","x")
shutil.copytree("mamahuebvo",lugar+"\\mamahuebvo")
'''

'''if not os.path.exists("movemela.txt"):
    open("movemela.txt","x")

shutil.move("movemela.txt",lugar)'''
