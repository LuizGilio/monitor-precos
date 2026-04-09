import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv
from src.logger import logger

load_dotenv()

def enviar_alerta(titulo: str, preco_anterior: float, preco_atual: float):
    remetente = os.getenv("EMAIL_REMETENTE")
    senha = os.getenv("EMAIL_SENHA")
    destinatario = os.getenv("EMAIL_DESTINATARIO")

    if not all([remetente, senha, destinatario]):
        logger.warning("Credenciais de e-mail não configuradas - alerta ignorado")
        return

    variacao = ((preco_atual - preco_anterior) / preco_anterior) * 100

    corpo = f"""
    Alerta de queda de preço!

    Livro: {titulo}
    Preço anterior: £{preco_anterior:.2f}    
    Preço atual: £{preco_atual:.2f}
    Variação: {variacao:1f}%
    """

    msg = MINEText(corpo)
    msg["Subject"] = f"Preço caiu: {titulo[:50]}"
    msg["From"] = remetente
    msg["To"] = destinatario

    try:
        with smtplib.SMTP_SLL("smtp.gmail.com", 465) as smtp:
            smtp.login(remetente, senha)
            smtp.sendmail(remetente, destinatario, msg.as_string())
            logger.info(f"Alerta enviado para {titulo}")
    except Exception as e:
        logger.error(f"Erro ao enviar e-mail: {e}")        