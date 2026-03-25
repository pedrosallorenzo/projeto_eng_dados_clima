# from src.extract_data import extract_weather_data
# from src.load_data import load_weather_data
# from src.transform_data import data_transformations

# import os
# from pathlib import Path
# from dotenv import load_dotenv

# import logging
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(mesage)s')

# Path("data").mkdir(parents=True, exist_ok=True)

# env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
# load_dotenv(env_path)

# API_KEY = os.getenv('api_key')

# url = f'https://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={API_KEY}'
# table_name = 'sp_weather'

# def pipeline():
#     try:
#         logging.info("ETAPA 1: EXTRACT")
#         extract_weather_data(url)

#         logging.info("ETAPA 2: TRANSFORM")
#         df = data_transformations()

#         logging.info("ETAPA 3: LOAD")
#         load_weather_data(table_name, df)

#         print("\n" + "="*60)

#     except Exception as e:
#         logging.error(f"x ERRO no Pipeline: {e}")
#         import traceback # para saber exatamente o erro que deu
#         traceback.print_exc()

# pipeline()