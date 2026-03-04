class Pokemon:

    def __init__(self,descripcion,movimientos,tipos,stats):
        self.__descripcion=descripcion
        self.__movimientos=movimientos
        self.__tipos=tipos
        self.__stats=stats


    def __str__(self):
        return f"{self.nombre} {self.__tipos}"