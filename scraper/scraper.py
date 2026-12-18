
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

URL = "https://books.toscrape.com/"


def obtener_libros():

    url_actual = URL
    resultados = []

    while url_actual:

        print(f"Analizando: {url_actual}")

        response = requests.get(url_actual, timeout=10)
        response.encoding = "utf-8"
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        libros = soup.select("article.product_pod")

        for libro in libros:

            titulo = libro.select_one("h3 a")["title"]

            precio = libro.select_one(
                "p.price_color"
            ).get_text(strip=True)

            disponibilidad = libro.select_one(
                "p.instock.availability"
            ).get_text(strip=True)

            rating = libro.select_one("p.star-rating")
            calificacion = rating["class"][1]

            resultados.append({
                "titulo": titulo,
                "precio": precio,
                "disponibilidad": disponibilidad,
                "calificacion": calificacion
            })

        siguiente = soup.select_one("li.next a")

        if siguiente:
            url_actual = urljoin(url_actual, siguiente["href"])
        else:
            url_actual = None

        time.sleep(0.5)

    return resultados
