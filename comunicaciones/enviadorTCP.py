import  socket as sk
import time


sock=sk.socket(sk.AF_INET,sk.SOCK_STREAM)

mensaje=input("Ingresa el mensaje que quieras enviar \n>> ")

sock.connect(("127.0.0.1",12400))

salir=True
while salir:
    mensaje=input("Ingresa el mensaje que quieras enviar.\n>> ")
    if mensaje=="salir":
        salir=False
    sock.send(mensaje.encode())
    time.sleep(1)
