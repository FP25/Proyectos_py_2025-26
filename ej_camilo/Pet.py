
class Pet:
    def __init__(self,**kwargs):

        self.validacionTxt(kwargs.get("nombre"))
        self.validacionTxt(kwargs.get("especie"))
        self.validacionNum(kwargs.get("edad"))

        self.__nombre=kwargs.get("nombre")
        self.__specie=kwargs.get("especie")
        self.__edad=kwargs.get("edad")
        self.__isVaccune=False



    @staticmethod
    def validacionTxt(cosa):

        txt=""
        txt=str (cosa)

        if txt.isnumeric():
            raise ValueError("No puedes introducir un numero.\n")

        if txt.strip()=="":
            raise ValueError("No se puede introducir un valor vacio.\n")


    @staticmethod
    def validacionNum(num):
        if type(num)!=int:
            raise ValueError("Pa pongase serio que o si no le meto un fierro ardiente por el chicloso.\n")
        if num<0:
            raise ValueError("La edad del animal no puede ser negativa.\n")




    def setNombre(self,nombre):
        self.validacionTxt(nombre)
        self.__nombre=nombre

    def setEspecie(self,especie):
        self.validacionTxt(especie)
        self.__specie=especie

    def setEdad(self,edad):
        self.validacionNum(edad)
        self.__edad=edad

    @property
    def ponVacuna(self):
        self.__isVaccune=True


    @property
    def vacunao(self):
        if self.__isVaccune:
            return "Esta vacunado."
        else:
            return "No esta vacunado."



    def __str__(self):
        return f"Tu mascota {self.__nombre} cuya especie es: {self.__specie} con una edad de: {self.__edad} {self.vacunao}"
