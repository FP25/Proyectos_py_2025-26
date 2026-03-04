class Participants:
    def __init__(self,**kwargs):

        self.validartxt(kwargs.get("nombre"))
        self.validaEmail(kwargs.get("correo"))

        self.__name=kwargs.get("nombre")
        self.__email=kwargs.get("correo")
        self.__isPaid=False


    @staticmethod
    def validartxt(cosa):
        txt=""
        txt= str(cosa)
        if txt.isnumeric():
            raise ValueError("No puede introducir un numero.\n")
        if txt.split()=="":
            raise ValueError("No puede introducir un valor vacio.\n")

    @staticmethod
    def validaEmail(correo):
        conta=0
        contp=0
        for i in range(len(correo)):
            if correo[i]=='@':
                conta+=1
            if correo[i]=='.':
                contp+=1
        if conta==0 or contp==0:
            raise ValueError("El correo introducido es invalido.\n")



    @property
    def estaSuscrito(self):
        if self.__isPaid:
            return "Esta suscrito."
        else:
            return "No esta suscrito."


    @property
    def pay(self):
        self.__isPaid=True

    @property
    def cancel(self):
        self.__isPaid=False


    def __str__(self):
        return f"El participante {self.__name} correo [{self.__email}] {self.estaSuscrito}"