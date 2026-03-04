import socket as sk

def daMensaje():
    sock=sk.socket(sk.AF_INET, sk.SOCK_DGRAM)

    puerto=("127.0.0.1",5005)


    salir=False


    while not salir:

        mensaje=input("Ingrese el mensaje. >> ").lower()

        if mensaje=="salir":
            salir=True

        sock.sendto(mensaje.encode(),puerto)


def recibeMensaje():
    sock=sk.socket(sk.AF_INET,sk.SOCK_DGRAM)

    sock.bind(("127.0.0.1",5015))

    print("Esperando por el mensaje.")

    info,direccion=sock.recvfrom(1024)

    dicci=info.decode()

    print(dicci)



daMensaje()

recibeMensaje()