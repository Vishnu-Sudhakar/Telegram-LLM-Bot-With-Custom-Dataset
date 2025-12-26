from rag.search import semantic_search
from rag.answer import generate_answer

def ask_question(question):
    docs, metas = semantic_search(question)

    answer, sources = generate_answer(question, docs, metas)

    return answer, sources
