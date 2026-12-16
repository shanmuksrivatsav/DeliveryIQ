import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

# Project paths
DATA_DIR = BASE_DIR / "data" / "raw"
DATABASE_PATH = BASE_DIR / "data" / "database" / "deliveryiq.db"

DOCUMENTS_DIR = BASE_DIR / "knowledge_base" / "documents"
FAISS_INDEX_DIR = BASE_DIR / "knowledge_base" / "faiss_index"

# LLM configuration
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

# Embedding configuration
EMBEDDING_MODEL = "all-MiniLM-L6-v2"