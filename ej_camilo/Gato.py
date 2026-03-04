import random

class Gato:

    def __init__(self,nombre,edad,viva=True):
        self.nombre= nombre
        self.edad = edad
        self.__id=self.__id_gato()
        self.__isAlive=viva

    @staticmethod
    def __id_gato():
        return random.randint(1,255)

    def __str__(self):
        return f"Soy {self.nombre}, y tengo {self.edad} años. ID: {self.__id}  , is alive? {self.__isAlive}"

    @property
    def get_id(self):
        return self.__id

