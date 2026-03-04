import random

class Student:

    def __init__(self,nombre):
        if len(nombre)==0:
            raise ValueError("Error, no se puede introducir un nombre vacio.")
        if nombre.isnumeric():
            raise ValueError("Error, no se puede introducir un nùmero de nombre.")
        self.__nombre = nombre
        self.__id = self.__generate_id()
        self.__notas=[]

    @property
    def get_name(self):
        return self.__nombre

    def set_name(self,newName):
        self.__nombre=newName

    @staticmethod
    def __generate_id():
        return random.randint(1,355)

    def add_grade(self,nota):
        self.__notas.append(nota)

    @property
    def media(self):
        media=0
        if self.__notas!=[]:
            suma=0
            for nota in self.__notas:
                suma+=nota
            media=(suma/len(self.__notas))
        else:
            media=0
        return media

    def __str__(self):
        return f"[ID: {self.__id}] {self.__nombre} --> Notas: {self.__notas} | Media: {self.media}"



try:
    estudiantes=[]
    st1=Student("Jose")
    st2=Student("Maria")
    st3=Student("Homero")
    st4=Student("Luis")
    st5=Student("Laura")
    estudiantes.append(st1)
    estudiantes.append(st2)
    estudiantes.append(st3)
    estudiantes.append(st4)
    estudiantes.append(st5)



    st1.add_grade(10)
    st1.add_grade(6)
    st1.add_grade(8)


    for estudiante in estudiantes:
        print(estudiante)
except ValueError as e:
    print(e)
