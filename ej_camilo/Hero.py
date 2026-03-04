class Hero:

    def __init__(self,nombre,raza,poder):

        if nombre.isnumeric() or nombre.strip()=="":
            raise ValueError("Nombre del heroe es invalido.")
        if raza not in ["humano", "elfo", "enano", "orco"]:
            raise ValueError("Raza invalida las unicas razas permitidas son: humano, elfo, enano, orco")
        if poder<0 or poder>100:
            raise ValueError("Error el poder se pasa de los parametros validos.")


        self.__nombre=nombre
        self.__raza=raza
        self.__poder=poder
        self.__inventario=[]
        self.__isAviable=True


    def setpower(self,poder):
        if poder<0 or poder>100:
            raise ValueError("Error el poder se pasa de los parametros validos.")
        self.__poder=poder

    @property
    def avilable(self):
        if self.__isAviable:
            self.__isAviable=False
        else:
            self.__isAviable=True


    def add_item(self,item):
        self.__inventario.append(item)

    def remove_item(self,item):
        if item not in self.__inventario:
            raise ValueError("El item que se quiere eliminar no esta en el inventario.")
        self.__inventario.remove(item)

    @property
    def getRaza(self):
        return self.__raza

    @property
    def getPoder(self):
        return self.__poder

    @property
    def getNombre(self):
        return self.__nombre

    @property
    def disponible(self):
        return self.__isAviable


    def __str__(self):
        return f"Heroe: {self.__nombre} — Raza: {self.__raza} — Poder: {self.__poder} — Objetos: {self.__inventario}  is aviable? {self.__isAviable}"
