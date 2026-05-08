import httpx
from app.rag import retrieve

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "tinyllama"


def retriever_agent(query: str) -> list:
    """Agent 1: Fetches relevant context chunks from vector store"""
    chunks = retrieve(query)
    return chunks


def answer_agent(query: str, chunks: list) -> str:
    """Agent 2: Generates grounded answer using retrieved context"""
    context = "\n".join(chunks)
    prompt = f"""You are a helpful assistant. Use only the context below to answer.

Context:
{context}

Question: {query}

Answer:"""

    response = httpx.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }, timeout=60)

    return response.json().get("response", "No response generated")


def run_agents(query: str) -> dict:
    """Orchestrator: runs Agent 1 then Agent 2 in sequence"""
    chunks = retriever_agent(query)
    response = answer_agent(query, chunks)
    return {"chunks": chunks, "response": response}