import openpyxl as ox

'''def getMediaAlum(tabla):

    for fila in range(2,tabla.max_column):
        nota=0
        for col in range(2,tabla.max_column):
            nota+=tabla.cell(fila,col).value

        print(tabla.cell(fila,1).value,"notas ==>",nota)'''

def getMediaAlum(tabla,nombreAlumno):
    nota=0
    for fil in range(1,tabla.max_column):
        if nombreAlumno==tabla.cell(fil,1).value:
            for col in range(1,tabla.max_column):
                if col>1:
                    nota+=tabla.cell(fil,col).value

    print(nombreAlumno,"Media ==>",nota/(tabla.max_column-2))

'''hojaExel=ox.load_workbook("miExel.xlsx") # nombre y su tipo
print(hojaExel.sheetnames)
hoja1=hojaExel["alumnos"]
getMediaAlum(hoja1,"Anabelle")'''

'''print(f"Fila: {hoja1.min_row}")
print(f"Fila: {hoja1.max_row}")
print(f"Columnas: {hoja1.min_column}")
print(f"Columnas: {hoja1.max_column}")
'''



