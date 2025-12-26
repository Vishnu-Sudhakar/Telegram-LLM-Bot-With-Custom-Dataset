from fastapi import FastAPI
from rag.qa import ask_question
from fastapi import FastAPI
from pydantic import BaseModel
from rag.qa import ask_question
from contextlib import asynccontextmanager
from fastapi import FastAPI
from rag.qa import ask_question
import os
import requests


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        ask_question("Warm up")
        print("RAG warmup complete")
    except Exception as e:
        print("Warmup failed:", e)

    yield  # App runs here

    # Shutdown (optional)
    print("RAG shutdown")

app = FastAPI(
    title="RAG API",
    description="NotebookLM-style RAG backend",
    version="1.0",
    lifespan=lifespan
)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_API = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str
    sources: list[str]

@app.post("/ask", response_model=AnswerResponse)
def ask(req: QuestionRequest):
    answer, sources = ask_question(req.question)
    return {
        "answer": answer,
        "sources": sources
    }
@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "rag-api"
    }
from contextlib import asynccontextmanager

@app.post("/telegram")
def telegram_webhook(update: dict):
    try:
        message = update.get("message", {})
        chat_id = message.get("chat", {}).get("id")
        text = message.get("text")

        if not chat_id or not text:
            return {"ok": True}

        answer, sources = ask_question(text)

        reply = answer
        if sources:
            reply += "\n\nSources:\n" + "\n".join(f"- {s}" for s in sources)

        requests.post(
            f"{TELEGRAM_API}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": reply
            }
        )

        return {"ok": True}

    except Exception as e:
        print("Telegram error:", e)
        return {"ok": False}

from rag.vectorstore import collection

@app.get("/debug/chroma")
def debug_chroma():
    return {
        "count": collection.count()
    }
