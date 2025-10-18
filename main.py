import os
import psycopg
import sys

print("[DUMMY] Iniciando teste de conexão...")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    print("[ERRO] Variável DATABASE_URL não encontrada!")
    sys.exit(1)

print(f"[DEBUG] DATABASE_URL usada: {DATABASE_URL}")

try:
    # Tenta conectar ao banco de dados
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()
            print("[SUCESSO] Conexão bem-sucedida!")
            print(f"[INFO] Versão do PostgreSQL: {version[0]}")
except Exception as e:
    print(f"[FALHA] Não foi possível conectar ao banco:")
    print(e)
