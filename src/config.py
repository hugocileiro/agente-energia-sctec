import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
ENERGY_API_URL = os.getenv("ENERGY_API_URL", "http://127.0.0.1:8000").rstrip("/")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite-preview")
HTTP_TIMEOUT = 5.0
MAX_ITERACOES = 4