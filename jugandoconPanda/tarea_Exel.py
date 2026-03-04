from runpy import run_path

import openpyxl as ox

def getCountStados(miEcel):
    contStados=0
    for fil in range(2,miEcel.max_row+1):
        if  miEcel.cell(fil,2).value != miEcel.cell(fil+1,2).value:
            contStados+=1
    return contStados

def recorreStados(miEcel):
    poblacionTotal=0
    eje={
        "lista estados":[]
    }
    for fil in range(2,miEcel.max_row+1):
        estado = miEcel.cell(fil, 2).value
        conda = miEcel.cell(fil, 3).value
        poblacion = miEcel.cell(fil, 4).value
        poblacionTotal+=poblacion
        if  miEcel.cell(fil,2).value != miEcel.cell(fil+1,2).value:
            eje["lista estados"].append({f"{estado}": {"poblacion Total: ": poblacionTotal, "condados":[]}})

    return eje


def getConda(miEcel):
    condados=[]
    for fil in range(2, miEcel.max_row + 1):
        if miEcel.cell(fil, 3).value != miEcel.cell(fil + 1, 3).value:
            condao=miEcel.cell(fil, 3).value
            condados.append(condao)
    print(condados)



mi_Exel=ox.load_workbook("censuspopdata.xlsx")
hoja=mi_Exel.active

'''mi_dic={
    "Pais":"Estados Unidos",
    "Cantidad de estados":getCountStados(hoja),
}'''

prueba={}
prueba=recorreStados(hoja)

recorreConda(hoja,prueba)


