import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(os.getenv("DATABASE_URL"))

def criar_tabela():
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS precos (
                    id SERIAL PRIMARY KEY,
                    titulo VARCHAR(255) NOT NULL,
                    preco NUMERIC(10, 2) NOT NULL,
                    disponibilidade VARCHAR(50),
                    coletado_em TIMESTAMP DEFAULT NOW()
                )
            """)
            conn.commit()
    finally:
        if conn:
            conn.close()

def salvar_preco(titulo: str, preco: float, disponibilidade: str):
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO precos (titulo, preco, disponibilidade)
                VALUES (%s, %s, %s)
            """, (titulo, preco, disponibilidade))
            conn.commit()
    finally:
        if conn:
            conn.close()

def buscar_preco_anterior(titulo: str) -> float | None:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT preco FROM precos
                WHERE titulo = %s
                ORDER BY coletado_em DESC
                LIMIT 1 OFFSET 1
            """, (titulo,))
            row = cur.fetchone()
            return float(row[0]) if row else None
    finally:
        if conn:
            conn.close()