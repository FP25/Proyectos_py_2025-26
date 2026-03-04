'''Biblioteca
Creemos un programa que gestione una pequeña colección de libros en una biblioteca usando una clase llamada Book (Intentemos crear códigos en archivos diferentes).

- Cada libro debe de tener los siguientes atributos privados:
  - __title: Título del libro (No puede estar vacío ni numérico además, el tamaño del título debe de ser de más de 5 caracteres).
  - __author: Nombre del autor que escribió el libro (No puede estar vacío ni numérico).
  - __price: Precio en euros (solo números positivos).
  - __isbn: Código de identificación único (Igual que el ID que creamos en el anterior, pero la cantidad de caracteres aquí serán de 25).

- El programa debe de validar con ValueError los errores mencionados anteriormente.
- Implementa una propiedad de descuento. Será True si vale más de 25.00/False si no lo hace. Además, antes de retornar, descontará al precio original 10€ en caso de ser True.
- Implementa el método __str__ para mostrar:
  - [ISBN: numero] "Nombre del libro" de "Nombre de autor" -> Precio€ '''
import random
import secrets


class Book:

    def __init__(self,titulo,autor,precio):

        self.__hacer_Validaciones(titulo,autor,precio)

        self.__titulo=titulo
        self.__autor=autor
        self.__precio=precio
        #self.__isbn=self.__generar_isbn

    @property
    def __isbn(self):
        return secrets.token_hex(16)

    @property
    def descuento(self):
        if self.__precio>25:
            self.__precio-=10
            return True
        else:
            return False


    def __hacer_Validaciones(self,titulo,autor,precio):
        self.__validar_Titulo(titulo)
        self.__validar_Autor(autor)
        self.__validar_Precio(precio)


    @staticmethod
    def __validar_Titulo(titulo):
        if len(titulo)<5:
            raise ValueError("El titulo tiene que tener mas de 5 caracteres.")
        if not titulo:
            raise ValueError("No se puede introducir un titulo vacio.")
        if titulo.isnumeric():
            raise ValueError("No se puede introducir un nùmero de titulo.")


    @staticmethod
    def __validar_Autor(autor):
        if not autor:
            raise ValueError("No se puede introducir un titulo vacio.")
        if autor.isnumeric():
            raise ValueError("No se puede introducir un nùmero de titulo.")


    @staticmethod
    def __validar_Precio(precio):
        if precio<0:
            raise ValueError("El precio tine que ser positivo.")


    def __str__(self):
        return f"Titulo {self.__titulo} autor {self.__autor} preio {self.__precio} isbn {self.__isbn}"





salir=True
biblioteca=[]

while salir:
    print("1) Añadir libro")
    print("2) Ver biblioteca")
    print("3) Salir")
    choise=int(input("=>"))
    try:
        if choise==1:
            titulo=input(">> Titulo ")
            autor=input(">> autor ")
            precio=float(input(">> precio "))
            book=Book(titulo,autor,precio)
            biblioteca.append(book)
        elif choise==2:
            for book in biblioteca:
                print(book)
        elif choise==3:
            salir=False
        else:
            print("Opciòn invalida")
    except ValueError as e:
        print("[Error]",e, sep="=>")

