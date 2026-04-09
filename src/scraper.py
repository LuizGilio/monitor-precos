import requests
from bs4 import BeautifulSoup
from src.logger import logger

URL_BASE = "https://books.toscrape.com/catalogue/"
URL_INICIO = "https://books.toscrape.com/catalogue/page-1.html"

def raspar_pagina(url: str) -> list[dict]:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        livros = []
        for artigo in soup.find_all("article", class_="product_pod"):
            titulo = artigo.h3.a["title"]

            preco_texto = artigo.find("p", class_="price_color").text
            preco = float(preco_texto.replace("£", "").replace("Â", "").strip())

            disponibilidade = artigo.find("p", class_="instock availability").text.strip()

            livros.append({
                "titulo": titulo,
                "preco": preco,
                "disponibilidade": disponibilidade
            })

        logger.info(f"{len(livros)} livros extraídos de {url}")     
        return livros


    except Exception as e:
        logger.error(f"Erro ao raspar {url}: {e}")
        return[]

def raspar_todas_paginas(limite: int = 5) -> list[dict]:
    todos = []
    url = URL_INICIO

    for pagina in range(1, limite + 1):
        url = f"{URL_BASE}page-{pagina}.html"
        livros = raspar_pagina(url)
        if not livros:
            break
        todos.extend(livros)

    logger.info(f"Total extraído: {len(todos)} livros")
    return todos                    