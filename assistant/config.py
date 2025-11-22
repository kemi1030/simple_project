import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "./chromadb/")
MCP_API_URL = os.getenv("MCP_API_URL", "http://localhost:8000")
