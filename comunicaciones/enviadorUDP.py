import  socket as sk
import time


conexion=sk.socket(sk.AF_INET,sk.SOCK_DGRAM)

salir=True

while salir:
    mensaje=input("Ingresa el mensaje que quieras enviar.\n>> ")
    if mensaje=="salir":
        salir=False

    conexion.sendto(mensaje.encode(),("127.0.0.1",5002))
    print()
    print("Mensaje enviado.")

