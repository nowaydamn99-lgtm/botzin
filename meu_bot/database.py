import sqlite3
from datetime import datetime


DB_NAME = "database.db"


def get_connection():
return sqlite3.connect(DB_NAME, check_same_thread=False)




def init_db():
conn = get_connection()
cur = conn.cursor()


cur.execute("""
CREATE TABLE IF NOT EXISTS grupos (
id INTEGER PRIMARY KEY AUTOINCREMENT,
telegram_id INTEGER UNIQUE,
nome TEXT,
data_entrada TEXT,
ativo INTEGER DEFAULT 1
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS mensagens (
id INTEGER PRIMARY KEY AUTOINCREMENT,
conteudo TEXT,
tipo TEXT,
ativo INTEGER DEFAULT 1
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS logs_envio (
id INTEGER PRIMARY KEY AUTOINCREMENT,
grupo_id INTEGER,
mensagem_id INTEGER,
data_envio TEXT,
status TEXT
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS agendamentos (
id INTEGER PRIMARY KEY AUTOINCREMENT,
tipo TEXT,
valor TEXT,
ativo INTEGER DEFAULT 1
)
""")


conn.commit()
conn.close()