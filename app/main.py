from fastapi import FastAPI, Query
from app.rag import ingest_docs
from app.agents import run_agents
from app.governance import log_audit
from app.observability import RequestTracker, count_tokens, is_hallucination

app = FastAPI(title="RAG Ops Demo", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ingest")
def ingest():
    result = ingest_docs()
    return result


@app.post("/query")
def query(q: str = Query(..., description="Your question")):
    tracker = RequestTracker()
    tracker.start()

    result = run_agents(q)

    latency = tracker.stop()
    chunks = result["chunks"]
    response = result["response"]

    token_count = count_tokens(response)
    hallucination_flag = is_hallucination(response, chunks)

    log_audit(
        user_id="user_001",
        prompt=q,
        chunks=chunks,
        response=response,
        latency_ms=latency
    )

    return {
        "query": q,
        "response": response,
        "retrieved_chunks": chunks,
        "observability": {
            "latency_ms": latency,
            "token_count": token_count,
            "hallucination_flagged": hallucination_flag
        }
    }