import random
import secrets

class Hotel:

    def __init__(self,**kwargs):
        self.__validaciones(kwargs.get("nombre"),kwargs.get("habitacion"))

        self.__nombre=kwargs.get("nombre")
        self.__tipo_habitacion=kwargs.get("habitacion")
        self.__noches=random.randint(1,7)
        self.__tarifa=round(random.uniform(30,60),2)
        self.__descuento=round(random.uniform(1,100),2)
        self.__code=secrets.token_hex(8)


    @staticmethod
    def __validaciones(nombre,habitacion):
        if len(nombre)==0 or nombre==" ":
            raise ValueError("El nombre no puede estar vacio.")
        if habitacion not in ["individual","doble"]:
            raise ValueError("El tipo de habitacion introducida no es valida.")

    @property
    def __aplica_descuento(self):
        descunto=self.__descuento/100
        aplicando=self.__tarifa*descunto
        return round((self.__tarifa-aplicando),2)

    def get_hab(self):
        return self.__tipo_habitacion

    def get_aplica_descuento(self):
        return self.__aplica_descuento


    def __str__(self):
        return f"[{self.__code}] {self.__nombre} : {self.__tipo_habitacion} -> [{self.__noches}] noches x [{self.get_aplica_descuento()}]"
