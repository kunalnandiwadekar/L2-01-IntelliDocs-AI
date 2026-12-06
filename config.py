import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent #to find project folder

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

TEMPERATURE = 0.2

DOCUMENT_DIR = BASE_DIR / "documents" #loc of pdf and txt files

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5" #char into numerical

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

TOP_K = 5

if not API_KEY:
    raise ValueError("GROQ_API_KEY is missing.")