class Jugador:
    def __init__(self,nombre):
        self.__rank=0
        self.__nombe=nombre
        self.__dondeva=0
        self.__acabo=False
        self.__aciertos=0
        self.__errores=0
        self.__pregSolves=[]

    @property
    def getAciertos(self):
        return self.__aciertos

    @property
    def getErrores(self):
        return self.__errores

    @property
    def getNombe(self):
        return self.__nombe

    @property
    def getDondeva(self):
        return self.__dondeva

    @property
    def getStado(self):
        return self.__acabo

    @property
    def getRank(self):
        return self.__rank

    @property
    def getPregHechas(self):
        return self.__pregSolves

    def setDondEsta(self,esta):
        self.__dondeva= int(esta)

    def setAciertos(self,acierto):
        self.__aciertos=int (acierto)

    def setErrores(self,errores):
        self.__errores=int (errores)

    def setPregsHechas(self,preg):
        self.__pregSolves=preg

    def setStao(self,estado):
        self.__acabo=estado

    def setRank(self,ranking):
        self.__rank=ranking


    def he_acabao(self):
        self.__acabo=True


    def addAcierto(self):
        self.__aciertos+=1

    def addError(self):
        self.__errores +=1

    def addPregHecha(self,preg):
        self.__pregSolves.append(int(preg))


    @property
    def  datosJugador(self):
        return f"{self.__nombe};{self.__dondeva};{self.__acabo};{self.__rank};{self.__aciertos};{self.__errores};{self.__pregSolves}"