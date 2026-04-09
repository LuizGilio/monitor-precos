from src.scraper import raspar_todas_paginas
from src.database import criar_tabela, salvar_preco, buscar_preco_anterior
from src.notifier import enviar_alerta
from src.logger import logger

LIMITE_ALERTA = 10.00

def executar():
    logger.info("Monitor iniciado")
    criar_tabela()

    livros = raspar_todas_paginas(limite=5)

    titulos_processados = set()

    for livro in livros:
        titulo = livro["titulo"]
        preco_atual = livro["preco"]
        disponibilidade = livro["disponibilidade"]

        if titulo in titulos_processados:
            logger.info(f"Duplicata ignorada: {titulo}")
            continue

        titulos_processados.add(titulo)

        preco_anterior = buscar_preco_anterior(titulo)

        if preco_anterior and preco_atual < preco_anterior:
            logger.info(f"Queda detectada: {titulo} — £{preco_anterior} -> £{preco_atual}")
            enviar_alerta(titulo, preco_anterior, preco_atual)

        if preco_atual < LIMITE_ALERTA:
            logger.info(f"Preço abaixo do limite: {titulo} — £{preco_atual}")

        salvar_preco(titulo, preco_atual, disponibilidade)

    logger.info("Monitor finalizado")

if __name__ == "__main__":
    executar()