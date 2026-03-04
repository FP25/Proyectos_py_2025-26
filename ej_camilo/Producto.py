class Producto:
    def __init__(self,nombre,cantidad,precio):
        self.__nombre=nombre
        self.__cantidad = cantidad
        self.__precio = precio


    @property
    def get_total(self):
        return self.__cantidad*self.__precio

    def __str__(self):
        return f"[Nombre: {self.__nombre}, cantidad: {self.__cantidad}, precio: {self.__precio}]"



p1=Producto("PVC",65,50)
p2=Producto("Hito",4,200)

print(p1)
print(p1.get_total)