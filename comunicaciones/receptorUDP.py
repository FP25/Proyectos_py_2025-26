import socket as sk


conexion=sk.socket(sk.AF_INET,sk.SOCK_DGRAM)

conexion.bind(("127.0.0.1",5002))

print("Puerto abierto en 5002")


salir=True

while salir:
    datos,direccion=conexion.recvfrom(1024)
    if datos.decode()=="salir":
        salir=False
    print(f"La direccion proviene de: {direccion} y esa info es:\n>> {datos.decode()}")
