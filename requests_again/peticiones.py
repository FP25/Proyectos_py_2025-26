from pprint import pprint

import requests


wiki_url="https://www.eltiempo.es/"
api_url="https://pokeapi.co/api/v2/pokemon/pikachu"
cosas_api="https://pokeapi.co/api/v2/"

#nombre=input("Introduce el nombre del pokemon\n >> ")
llamada_info=requests.get(api_url).json()
llamada_poke=requests.get(api_url).json()



#pprint(llamada_poke["moves"])
print()
tipo=llamada_poke["types"][0]["type"]["name"]
print()
pprint(llamada_poke["stats"])
print()
