import pickle
import socket as sk

def mostrar(tabla):
    for fila in tabla:
        print(fila)

def recibeMensaje():
    sock=sk.socket(sk.AF_INET,sk.SOCK_DGRAM)

    sock.bind(("127.0.0.1",5005))

    mensaje=[]

    print("Esperando por el mensaje.")

    salir=False

    while not salir:
        info,direccion=sock.recvfrom(1024)

        remanente=info.decode().split()
        persona=remanente[len(remanente)-1]
        txt=""
        for i in range(len(remanente)-1):
            txt+=remanente[i]+" "


        if info.decode()=="salir":
            salir=True
        else:
            mensaje.append([txt,persona])

            print(f"Mensaje recibido. {info.decode()}")


    return mensaje

def daMensaje(mensajes):
    sock=sk.socket(sk.AF_INET, sk.SOCK_DGRAM)

    puerto=("127.0.0.1",5015)

    dicci={}

    dicci["mensajes_totales"]=len(mensajes)
    dicci["ultimo_mensaje"]=mensajes[len(mensajes)-1]


    envia=pickle.dumps(dicci)
    sock.sendto(envia,puerto)




mensajes=(recibeMensaje())

mostrar(mensajes)

daMensaje(mensajes)