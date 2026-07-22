import os
from dotenv import load_dotenv

load_dotenv()

# =========================
# Groq
# =========================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.3-70b-versatile"

# =========================
# Email
# =========================

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

# =========================
# PostgreSQL
# =========================

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 5443))
DB_NAME = os.getenv("DB_NAME", "customer_support")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

# =========================
# RAG
# =========================

DOCUMENTS_PATH = "documents"
FAISS_INDEX_PATH = "faiss_index"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# =========================
# Agent
# =========================

DEFAULT_THREAD_ID = "customer_001"