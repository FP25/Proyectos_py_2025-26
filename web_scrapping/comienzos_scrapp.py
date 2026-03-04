import ssl
import urllib
from bs4 import BeautifulSoup as sopa
import requests

url = "https://goalkicker.com/"

def sopea(url):
    response = requests.get(url, verify=False)
    return sopa(response.content, "html.parser")

def getDownloadBookLink(link_fragment):
    specific_url = url+link_fragment
    sopa_libro = sopea(specific_url).find("button", class_="download")
    boton = sopa_libro.get("onclick")
    libro_pdf = boton.split("'")[1]
    return specific_url+libro_pdf

libros = sopea(url).find_all("div", class_="bookContainer grow")
links = [libro.a["href"] for libro in libros]

for link in links:
    linkDescarga = getDownloadBookLink(link)
    print(f"Descargando: {linkDescarga}\n__________________________________\n")
    #wget.download(linkDescarga)
    scontext = ssl.SSLContext(ssl.PROTOCOL_TLS)
    scontext.verify_mode = ssl.VerifyMode.CERT_NONE
    g = urllib.request.urlopen(url=linkDescarga, context=scontext)
    with open(f'{link[:-1]}.pdf', 'b+w') as f:
        f.write(g.read())