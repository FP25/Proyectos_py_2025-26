import os
import random as ran

from Jugador import *

def mostrarlimpio(talba): #relleno necesario
    for fila in talba:
        print(' '.join(map(str, fila)))

def creaCsv(nombre):
    if os.path.exists(nombre):
        print("ya exixte")
    else:
        open(nombre,"x",encoding="UTF-8")
        if nombre=="jugadores.csv":
            with open(nombre,"a",encoding="utf-8")as f:
                f.write("nombre;donde va;acabo;rank;aciertos;errores;preguntas hechas \n")

def leePreguntas():
    cont=0 # Pa que no se vea la fila de la info
    preguntas=[] #guarda las pregs
    with open("preguntas.csv","r",encoding="utf-8")as f:
        for linea in f:
            if cont>0:
                preguntas.append(linea.strip().lower().split(","))
            cont+=1
    return preguntas

def creaPregunta(preguntsa,preguntasHechas):
    pregRan =ran.randint(0, len(preguntsa) - 1)
    while pregRan in preguntasHechas:  # ya no hay preguntas repetidas
        pregRan = ran.randint(0, len(preguntsa)-1)
    preg=preguntsa[pregRan]
    info = [f"Pregunta: {preg[0]}\n a) {preg[1]}\n b) {preg[2]}\n c) {preg[3]}\n d) {preg[4]}", preg[5],preguntsa,pregRan]
    return info

def jugar(jugador,info,ficheroPly,jugadores): # hay bemo
    sacame=False
    preguntas=[] # lo inicializo solo pal mensaje :U
    while not sacame:
        pregunta=info # estructura: pregunta-0, respuesta-1, list_preguntas-2, numPregunta-3
        resPreg=pregunta[1]
        preguntas = pregunta[2]
        print(pregunta[0])
        print(resPreg)
        jugador.setDondEsta(pregunta[3]) # guarda en que pregunta va
        respuesta=input("Cual es la respuesta? Por cierto, ten encuenta las tildes y espacios (Si quieres dejar de jugar escribe salir)\n >> ").lower()
        if respuesta=="salir":
            sacame=True
        elif respuesta==resPreg:
            print("Correcto! :D")
            jugador.addAcierto()
            jugador.addPregHecha(int(pregunta[3]))
            if len(jugador.getPregHechas)==len(preguntas):
                print(f"Bueno como que hemos acabado. Tus resutados fueron:\n -Respuestas correctas: {jugador.getAciertos}\n -Respuestas incorrecta: {jugador.getErrores}")
                jugador.he_acabao()
                sacame=True
                ponRango(jugador)

            else:
                info = creaPregunta(preguntas,jugador.getPregHechas)
        else:
            print("Buuuu toca estudiar! (lo mira fijamente con desepción) :|")
            jugador.addError()
            jugador.addPregHecha(int(pregunta[3]))
            if len(jugador.getPregHechas) == len(preguntas):
                print(f"Bueno como que hemos acabado. Tus resutados fueron:\n -Respuestas correctas: {jugador.getAciertos}\n -Respuestas incorrecta: {jugador.getErrores}")
                jugador.he_acabao()
                sacame=True
                ponRango(jugador)
            else:
                info = creaPregunta(preguntas, jugador.getPregHechas)
    ponRango(jugador)
    guardaDatos(jugador, ficheroPly, jugadores)  # Guarda los datos siempre y cuando exista el jugador
    if len(jugador.getPregHechas)!=len(preguntas):
        print("Ah bn adios master.")

def guardaDatos(jugador,fichero,jugadores): #hecho medio dormido otra vez
    with open(fichero, "w", encoding="utf-8") as f:
        f.write("nombre;donde va;acabo;rank;aciertos;errores;preguntas hechas \n")
    for i in range(len(jugadores)):
        player=""
        if jugador.getNombe==jugadores[i][0]:
            player=jugador.datosJugador
        else:
            for j in range(7): # cantidad de datos a mano
                if j <6:
                    player += jugadores[i][j] + ";"
                else:
                    player += jugadores[i][j].split("\n")[0] #esto es solo para quitar un salto de espacio que dañaba el diseño de csv
        with open(fichero,"a",encoding="utf-8")as fl:
            fl.write(player+"\n")

def determinaPlayer(fichero,nombre): # me convence
    nombresCSV=[]
    players=[]
    esNuevo=True
    infoply=""
    cont=0
    with open(fichero,"r",encoding="utf-8")as f:
        for linea in f:
            if cont>0:
                nombresCSV.append(linea.split(";")[0])
                players.append(linea.split(";"))
            cont+=1
    for i in range(len(nombresCSV)):
        if nombre==nombresCSV[i]:
            infoply=players[i]
            esNuevo=False

    return [esNuevo,infoply,players]

def registraJugador(fichero): # al nene se le dio duro y termino tiezo
    jugadorName=input("Introduzca el nombre de jugador\n >> ").lower().strip()
    newPlayer=determinaPlayer(fichero,jugadorName)[0]
    if newPlayer:
        j1=Jugador(jugadorName)
        with open(fichero,"a",encoding="UTF-8") as f:
            f.write(j1.datosJugador+"\n")

        dataPly=determinaPlayer(fichero, jugadorName)[2]
        pregs=leePreguntas()
        info=creaPregunta(pregs,j1.getPregHechas)
        jugar(j1,info,fichero,dataPly)
    else:
        dataPly = determinaPlayer(fichero, jugadorName)[2]
        infoOldPlayer=determinaPlayer(fichero,jugadorName)[1]
        jOld=Jugador(infoOldPlayer[0])
        jOld.setDondEsta(infoOldPlayer[1])
        if infoOldPlayer[2].lower()=='true':
            jOld.setStao(True)
        else:
            jOld.setStao(False)

        jOld.setRank(infoOldPlayer[3])
        jOld.setAciertos(infoOldPlayer[4])
        jOld.setErrores(infoOldPlayer[5])
        cos= infoOldPlayer[6][1:-2] #quita parentesis
        if len(cos)<=0:
            jOld.setPregsHechas([])
        else:
            lisya=list(int (n) for n in cos.split(",")) # lo vuelve lista de numeros
            jOld.setPregsHechas(lisya)
        pregs = leePreguntas()
        preg=pregs[jOld.getDondeva] # Carga la pregunta en donde quedo
        info = [f"{preg[0]}\n a) {preg[1]}\n b) {preg[2]}\n c) {preg[3]}\n d) {preg[4]}", preg[5],pregs,jOld.getDondeva]
        if jOld.getStado=="True":
            if input("Hey mi amigo no volvemos a ver, quieres volver a jugar ? (S/N)\n >> ").lower()=="s":
                jOld.setStao(False)
                jOld.setRank(0)
                jOld.setAciertos(0)
                jOld.setErrores(0)
                jOld.setPregsHechas([])
                jugar(jOld,info,fichero,dataPly)
            else:
                print("bueno hasta la proxima.")
        else:
            print(f"Bienvenido de vuelta {jOld.getNombe}, ahora si sabes?")
            jugar(jOld,info,fichero,dataPly)

def ordenaRanking():
    hanAcabado=[]
    noLoHan=[]
    jugadores=determinaPlayer("jugadores.csv","")[2]
    for i in range(len(jugadores)): # separa X estado
        if jugadores[i][2]=='True':
            hanAcabado.append(jugadores[i])
        else:
            noLoHan.append(jugadores[i])
    camb = True
    while camb:
        camb = False
        for i in range(len(noLoHan) - 1):
            if int(noLoHan[i][3]) > int(noLoHan[i + 1][3]):
                noLoHan[i], noLoHan[i + 1] = noLoHan[i + 1], noLoHan[i]
                camb = True
    while camb:
        camb = False
        for i in range(len(hanAcabado) - 1):
            if int(hanAcabado[i][3]) > int(hanAcabado[i + 1][3]):
                hanAcabado[i], hanAcabado[i + 1] = hanAcabado[i + 1], hanAcabado[i]
                camb = True

    print("Jugadores que han acabado:")
    mostrarlimpio(hanAcabado)
    print("Jugadores que no han acabado:")
    mostrarlimpio(noLoHan)

def ponRango(jugador): # a los aciertos se le restan los errores y de ahi se recorre la lista para ver el orden
    jugadores=determinaPlayer("jugadores.csv","")[2]
    camb = True
    while camb:
        camb = False
        for i in range(len(jugadores) - 1):
            sumaAE = int(jugadores[i][4]) - int(jugadores[i][5])
            sumaAENxt = int(jugadores[i + 1][4]) - int(jugadores[i + 1][5])
            if sumaAE < sumaAENxt:
                jugadores[i], jugadores[i + 1] = jugadores[i + 1], jugadores[i]
                camb = True

    for i in range(len(jugadores)):
        if jugadores[i][0]==jugador.getNombe:
            jugador.setRank(i+1)

creaCsv("jugadores.csv")

fuera=False
while not fuera:
    decicion=input("Bienvenido a este juego de trivias chafa que te gustaria hacer?\n 1) Jugar\n 2) Ver ranking\n 3) salir\n >> ")
    if  decicion=='1':
        registraJugador("jugadores.csv")
        fuera=True
    elif decicion=='2':
        ordenaRanking()
    elif decicion=='3':
        print("bye-bye")
        fuera=True
    else:
        print("Dato introducido erroneo.")