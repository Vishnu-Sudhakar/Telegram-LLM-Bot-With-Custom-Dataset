from ingest.ingest_docx import load_docx
from ingest.chunker import chunk_paragraphs
from rag.store import store_chunks
from rag.vectorstore import collection
from utils.file_hash import get_file_hash

FILE_PATH = "data/raw_files/SCS.docx"
FILE_NAME = "SCS.docx"

file_hash = get_file_hash(FILE_PATH)

paras = load_docx(FILE_PATH)
chunks = chunk_paragraphs(paras, FILE_NAME)

store_chunks(chunks, FILE_NAME, file_hash)

print("Total chunks in DB:", collection.count())

# Test question
from rag.qa import ask_question

question = "Explain WIP Planning as described in the SCS document."

answer, sources = ask_question(question)

print("\nQUESTION:", question)
print("\nANSWER:", answer)
print("\nSOURCES:")
for s in sources:
    print("-", s)
