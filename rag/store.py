from rag.embeddings import embed_text
from rag.vectorstore import collection, delete_by_file

def store_chunks(chunks, file_name, file_hash):
    # delete old chunks for this file
    delete_by_file(file_name)

    for idx, chunk in enumerate(chunks):
        metadata = chunk["metadata"]
        metadata["file_hash"] = file_hash

        embedding = embed_text(chunk["text"])

        collection.add(
            documents=[chunk["text"]],
            embeddings=[embedding],
            metadatas=[metadata],
            ids=[f"{file_name}_{file_hash}_{idx}"]
        )
