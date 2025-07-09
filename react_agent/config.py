import os

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

SERPER_API_KEY = os.getenv("SERPER_API_KEY")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPEN_WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API_KEY")

# OPENAI_MODEL = 'gpt-3.5-turbo'
OPENAI_MODEL = 'gpt-4o-mini'

