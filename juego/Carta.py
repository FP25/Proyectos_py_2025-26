class Carta:

    def __init__(self,nombre,tipo,valor,):
        self.nombre=nombre
        self.tipo=tipo
        self.valor=valor


    def __str__(self):
        return f"{self.nombre} de {self.tipo}"