import chromadb
from chromadb.config import Settings
import os
import chromadb
from chromadb.config import Settings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHROMA_PATH = os.path.join(BASE_DIR, "data", "chroma_db")

client = chromadb.Client(
    Settings(
        persist_directory=CHROMA_PATH,
        anonymized_telemetry=False
    )
)

collection = client.get_or_create_collection("documents")


collection = client.get_or_create_collection("documents")
def delete_by_file(file_name: str):
    collection.delete(
        where={"file": file_name}
    )


print("CHROMA PATH:", CHROMA_PATH)
