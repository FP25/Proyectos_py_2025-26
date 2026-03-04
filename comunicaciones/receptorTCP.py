import socket as sk


sock=sk.socket(sk.AF_INET,sk.SOCK_STREAM)
sock.bind(("127.0.0.1",12400))

sock.listen(1)
print("El receptor esta espeprando..")

connection,direction=sock.accept()
print(f"Puerto abierto en {direction} ")

salir=True

while salir:
    datos=connection.recv(1024)
    if not datos:
        salir=False
    print(f"La direccion proviene de: {datos.decode()}")

connection.close()