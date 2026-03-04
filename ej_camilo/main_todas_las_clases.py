from _functools import reduce

from ej_camilo.Hotel import *
from ej_camilo.Pet import *
from ej_camilo.Participants import *
from ej_camilo.Gato import *
from ej_camilo.Hero import *



'''gato=Gato("xia",3)

print(gato)'''

'''salir = True
huespeds = []

while salir:
    print("Bienvenido a esta mini reserva de hotel")
    print("1. Añadir huésped")
    print("2. Ver los huéspedes")
    print("3. Filtrar los que tengan habitación individual o doble")
    print("4. Suma total del dinero pagado por los huéspedes en mi hotel")
    print("5. Salir")
    ops = int(input(">> >> "))
    try:
        if ops == 1:
            nombre = input("ingrese nobre\n>> ")
            habitacion = input("ingrese el tipo de habitacion \n Individual \n Doble \n>> ")
            reserva = Hotel(nombre=nombre, habitacion=habitacion.lower())
            huespeds.append(reserva)
            print("~~~~~~~~~~~Usuario añadido correctamente~~~~~~~~~~~~\n")

        elif ops == 2:
            for huesped in huespeds:
                print(huesped)
            print()

        elif ops == 3:
            tipoHabitacion = input("Que tipo de habitacion quieres ver Individual o Doble\n>> ").lower().strip()
            for huesped in huespeds:
                if huesped.get_hab()==tipoHabitacion:
                    print(huesped)
            print()

        elif ops == 4:
            suma=0
            for huesped in huespeds:
                suma+=huesped.get_aplica_descuento()
            print("La suma total de los huespeds es:",suma)
            print()

        elif ops == 5:
            salir = False
        else:
            print("Opciòn invalida.")

    except ValueError as e:
        print("[Error]", e, sep="=>")
        print()
'''

'''try:
    pets = []
    m1=Pet(nombre="José",especie="Françua",edad=2)
    m2=Pet(nombre="yox",especie="perro",edad=3)
    m3=Pet(nombre="pepe",especie="cerdo",edad=5)
    m4=Pet(nombre="marino",especie="nutria",edad=15)

    m1.ponVacuna
    m3.ponVacuna
    pets.append(m1)
    pets.append(m2)
    pets.append(m3)
    pets.append(m4)

    for pet in pets:
        print(pet)

except ValueError as e:
    print(e)'''

'''try:
    participantes=[]

    p1=Participants(nombre="Estiven",correo="comino@correo.com")
    p2=Participants(nombre="Pedro",correo="correo@fake.com")
    p3=Participants(nombre="Lilit",correo="mika@cosa.com")


    p2.pay
    p3.pay
    print(p3)
    p3.cancel

    participantes.append(p1)
    participantes.append(p2)
    participantes.append(p3)


    for per in participantes:
        print(per)


except ValueError as e:
    print(e)'''


heroes=[]
misiones=[]
mision={
    "title": str,
    "difficulty": int,
    "required_items": list[str],
    "reward": int
}

try:
    h1 =Hero("fas","orco",15)
    h1.add_item("gafas de sol")
    h1.add_item("paraguas")
    h1.add_item("enchufe")
    heroes.append(h1)
    h2=Hero("Arandel","elfo",78)
    h2.add_item("Arco Lunar")
    h2.add_item("Capa Etérea")
    h2.avilable
    heroes.append(h2)
    h3 = Hero("hedel", "elfo", 50)
    h3.add_item("Capa artica")
    h3.add_item("Espada sangrienta")
    heroes.append(h3)


except ValueError as e:
    print(e)

for heroe in heroes:
    print(heroe)


mision["title"]="Ordalía del Dragón"
mision["difficulty"]=50
mision["required_items"]=["Espada Sagrada"]
mision["reward"]=10
misiones.append(mision)

mision["title"]="Defender la Fortaleza"
mision["difficulty"]=25
mision["required_items"]=["Arco Lunar"]
mision["reward"]=5
misiones.append(mision)

print(misiones)

print()
filtraElfos=list(filter(lambda r :r.getRaza=="elfo",heroes))
filtraElfospoderosos=list(filter(lambda r :r.getRaza=="elfo" and r.getPoder>60,heroes))
for elfo in filtraElfospoderosos:
    print(elfo)

nombres_disponibles=list(map(lambda n:n.getNombre if n.disponible==True else None,heroes))
print(nombres_disponibles)

for heroe in heroes:
    if heroe.disponible==True:
        poder_de_los_disponibles=reduce(lambda pi,p1:pi+p1,heroes,0)
        print(poder_de_los_disponibles)
