import random
from juego.Carta import Carta


def repartirCartas(numCartas,reseptor,baraja):
    for i in range(numCartas):
        ran=random.randint(0,len(baraja)-1)
        reseptor.append(baraja[ran])
        baraja.pop(ran)

def mostrarMano(mano):
    for carta in mano:
        print(carta)
        if carta.nombre=="As":
            vAss=int(input("Que valor quieres el ass? "))
            print(carta.valor)
            print(carta.valor[0])
            print(carta.valor[1])
            valorPalAss(vAss, carta.valor)


def darSuma(mano):
    suma = 0
    for carta in mano:
        if carta.nombre=="As":
            suma+=valorPalAssCasa(suma, carta.valor)
        suma += carta.valor
    return suma

def juegaCasa(casa,baraja):
    suma=darSuma(casa)
    if suma<=16:
        repartirCartas(1,casa,baraja)

def valorPalAssCasa(suma,ass):
    valor=0
    if suma>12:
        valor=ass[0]
    elif suma<11:
        valor=ass[1]
    return valor

def valorPalAss(quiero,ass):
    valor=0
    if quiero==1:
        valor=ass[0]
    elif quiero==11:
        valor=ass[1]
    return valor

def generaBaraja():
    tipos = ["Palo", "Oro", "Espada", "Copa"]
    baraja=[]

    for i in range(len(tipos)):
        for j in range(1,11):
            if j==1:
                card=Carta("As",tipos[i],[1,11])
            elif j<8:
                card=Carta(j,tipos[i],j)
            else:
                muñeco=["Sota","Caballo","Rey"]
                card=Carta(muñeco[j-8],tipos[i],10)

            baraja.append(card)


    return baraja

def quienGana(vCasa,vJugador,casa):
    if vCasa>vJugador:
        print("Bien jugado, pero el ganador es la casa.")
        mostrarMano(casa)
    else:
        print("Felicidades has ganado.")
        print("Por si tenias curiosidad esta es la mano de la casa:")
        mostrarMano(casa)

baraja=generaBaraja()
casa=[]
jugador=[]

valorCasa=0
valorJugador=0
finJuego=False

repartirCartas(2,casa,baraja)
repartirCartas(2,jugador,baraja)

while not finJuego:

    print("Hasta el momento tus cartas son:")
    mostrarMano(jugador)

    valorJugador = darSuma(jugador)
    print(valorJugador)

    if input("Te plantas? ")=="si" or valorCasa>21 or valorJugador>22:
        finJuego=True
    else:
        juegaCasa(casa,baraja)
        repartirCartas(1,jugador,baraja)

    valorCasa=darSuma(casa)
    valorJugador=darSuma(jugador)

print()
quienGana(valorCasa,valorJugador,casa)