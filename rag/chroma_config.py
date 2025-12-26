import os
import chromadb
from chromadb.config import Settings

# Absolute project root
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

CHROMA_PATH = os.path.join(BASE_DIR, "data", "chroma_db")

print("🔗 USING CHROMA PATH:", CHROMA_PATH)

client = chromadb.Client(
    Settings(
        persist_directory=CHROMA_PATH,
        anonymized_telemetry=False
    )
)

collection = client.get_or_create_collection("documents")
