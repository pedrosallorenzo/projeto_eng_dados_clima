from sqlalchemy import create_engine, text # p/ conectar com o banco de dados e escrever comandos sql
from urllib.parse import quote_plus # evita erro na senha do banco
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
load_dotenv(env_path) # carrega as variáveis

user = os.getenv('user')
password = os.getenv('password')
database = os.getenv('database')
host = os.getenv('host')

def get_engine():
    return create_engine(
        f"mysql+pymysql://{user}:{quote_plus(password)}@{host}:3306/{database}")

engine = get_engine()

def load_weather_data(table_name:str, df):
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists='append',
        index=False
    )

    logging.info(f"Dados carregados com sucesso!\n")

    df_check = pd.read_sql(f'SELECT * FROM {table_name}', con=engine)
    logging.info(f"Total de registros na tabela: {len(df_check)}\n")