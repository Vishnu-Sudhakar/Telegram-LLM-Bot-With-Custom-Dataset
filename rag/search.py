from rag.embeddings import embed_text
from rag.vectorstore import collection

def semantic_search(question, top_k=5):
    query_embedding = embed_text(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    return documents, metadatas
