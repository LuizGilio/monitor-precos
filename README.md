# Monitor de Preços

Scraper que coleta preços de livros do site books.toscrape.com, armazena histórico no PostgreSQL e envia alertas por e-mail quando o preço cai.

## Tecnologias

- Python 3
- BeautifulSoup4
- PostgreSQL + psycopg2
- smtplib (envio de e-mail)

## Estrutura

 monitor-precos/
├── src/
│   ├── scraper.py    # coleta dados do site
│   ├── database.py   # armazena no PostgreSQL
│   ├── notifier.py   # envia alertas por e-mail
│   └── logger.py     # sistema de logs
├── main.py
├── requirements.txt
└── README.md

## Como rodar

### 1. Clonar e instalar dependências
```bash
git clone https://github.com/LuizGilio/monitor-precos
cd monitor-precos
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configurar variáveis de ambiente
Cria um arquivo `.env` na raiz:
DATABASE_URL=postgresql://usuario:senha@localhost:5432/monitor_db
EMAIL_REMETENTE=seu_email@gmail.com
EMAIL_SENHA=sua_senha_de_app
EMAIL_DESTINATARIO=seu_email@gmail.com

### 3. Criar o banco
```bash
sudo -u postgres psql
```
```sql
CREATE DATABASE monitor_db;
```

### 4. Executar
```bash
python3 main.py
```

## Funcionamento

- Raspa as 5 primeiras páginas do site (100 livros)
- Compara preço atual com o anterior no banco
- Envia alerta por e-mail se o preço caiu
- Alerta também quando preço está abaixo de £10.00
- Mantém histórico completo de preços para análise