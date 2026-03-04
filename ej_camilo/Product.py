import random
import secrets


class Product:

    def __init__(self,nombre,precio):
        self.__validar_Todo(nombre,precio)

        self.__name=nombre
        self.__price=precio
        self.__stock=self.__genera_stock()


    @staticmethod
    def __genera_stock():
        return random.randint(0,1)

    @property
    def __code(self):
        return secrets.token_hex(16)

    @property
    def isActive(self):
        if self.__stock>0:
            return True
        else:
            return False


    def __validar_Todo(self,nombre,precio):
        self.__comprobar_nombre(nombre)
        self.__comprobar_precio(precio)

    @staticmethod
    def __comprobar_nombre(nombre):
        if len(nombre)==0:
            raise ValueError("nombre no puede estar vacío.")
        if len(nombre)<3:
            raise ValueError("El nombre tiene que tener mas de 3 caracteres.")

    @staticmethod
    def __comprobar_precio(precio):
        if precio<0:
            raise ValueError("El precio debe ser positivo.")

    def __str__(self):
        return f"[{self.__code}] {self.__name} -> {self.__price} € (stock: [{self.__stock}])"




carrito=[]
salir=True

while salir:
    print("1) Añade producto")
    print("2) Ver carrito")
    print("3) Ver si mis productos estan activos")
    print("4) Salir")
    ops=int(input(">>>  "))

    try:
        if ops==1:
            nombre=input("Ingrese un nombre ")
            precio=float(input("Ingrese el precio "))
            carrito.append(Product(nombre,precio))
        elif ops==2:
            for procu in carrito:
                print(procu)
        elif ops==3:
            for procu in carrito:
                print(procu.isActive)
        elif ops==4:
            salir=False
        else:
            print("Opcion invalida.")

    except ValueError as e:
        print("[Error]",e,sep="=>")