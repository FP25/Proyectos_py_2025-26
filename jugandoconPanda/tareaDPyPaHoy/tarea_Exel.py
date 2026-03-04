import os.path
from pprint import pprint, pformat
from runpy import run_path

import openpyxl as ox

def guardarDaros(dic):
    if not os.path.exists("fichero_censo.txt"):
        open("fichero_censo.txt", "x")
    else:
        with open("fichero_censo.txt","a+",encoding="utf-8") as f:
            f.write(dic)
        print("Los datos del censo han sido guardados correctamente!")

def getCountStados(miEcel):
    contStados=0
    for fil in range(2,miEcel.max_row+1):
        if  miEcel.cell(fil,2).value != miEcel.cell(fil+1,2).value:
            contStados+=1
    return contStados

def recorreStados(miEcel):
    poblacionTotal=0
    poblacionTtlCon=0
    lista_estados=[]
    condaos=[]
    censos = []
    for fil in range(2,miEcel.max_row):
        censo = miEcel.cell(fil, 1).value
        estado = miEcel.cell(fil, 2).value
        conda = miEcel.cell(fil, 3).value
        poblacion = miEcel.cell(fil, 4).value
        poblacionTotal+=poblacion
        poblacionTtlCon+=poblacion

        if conda != miEcel.cell(fil + 1, 3).value:
            censos.append(censo)
            condaos.append({"nombre condado":conda,"poblacion total":poblacionTtlCon,"número censales":len(censos)})
            poblacionTtlCon=0
            censos=[]
        else:
            censos.append(censo)

        if  estado != miEcel.cell(fil+1,2).value:
            lista_estados.append({"nombre estado":estado,"poblacion Total: ": poblacionTotal, "condados":condaos})
            condaos=[]

    return lista_estados


mi_Exel=ox.load_workbook("censuspopdata.xlsx")
hoja=mi_Exel.active

mi_dic={
    "Pais":"Estados Unidos",
    "Cantidad de estados":getCountStados(hoja),
    "lista estados":recorreStados(hoja),
}
formateo=pformat(mi_dic,sort_dicts=False) # ajajjajajaj, enserio sirvio eso ? que random la logica de un dormido

guardarDaros(formateo)