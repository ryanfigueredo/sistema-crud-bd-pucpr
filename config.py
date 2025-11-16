import os

# Tenta carregar de variáveis de ambiente, senão usa valores padrão
DB_NAME = os.getenv('DB_NAME', 'loja_tde')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_HOST = os.getenv('DB_HOST', 'localhost')

# Constantes das tabelas
TABLE_CLIENTE = f"{DB_NAME}.cliente"
TABLE_CARRO = f"{DB_NAME}.carro"
TABLE_MODELO = f"{DB_NAME}.modelo"

