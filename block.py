import os
from dotenv import load_dotenv
from prefect_sqlalchemy import SqlAlchemyConnector

# Charger les variables d'environnement depuis le fichier .env.local
load_dotenv(".env.local")

# 1. On configure les informations de connexion
username = os.getenv("DB_USERNAME", "lauredie")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST", "localhost")
port = os.getenv("DB_PORT", "3306")
database = os.getenv("DB_NAME", "finance_db")

connection_string = f"mysql+mysqlconnector://{username}:{password}@{host}:{port}/{database}"

mysql_block = SqlAlchemyConnector(
    connection_info=connection_string
)

# 2. On sauvegarde ce block sous un nom que l'on pourra appeler plus tard
mysql_block.save(name="mysql-finance-db", overwrite=True)

print("✅ Block MySQL sauvegardé avec succès dans Prefect !")