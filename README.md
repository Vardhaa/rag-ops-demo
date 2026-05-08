# rag-ops-demo 🚀

A production-style RAG pipeline with observability, governance logging, and a 2-agent orchestration setup — built with FastAPI, ChromaDB, sentence-transformers, and TinyLlama via Ollama.

## Architecture


  User Query
      │
      ▼
┌─────────────────────────────┐
│     FastAPI (main.py)       │
│  /ingest  │  /query         │
└─────┬─────┴──────┬──────────┘
│            │
▼            ▼
RAG Ingest    Agent Orchestrator (agents.py)
(rag.py)         │
│      ┌────┴────────┐
│      ▼             ▼
│  Retriever     Answer
│  Agent         Agent
│  (ChromaDB)    (TinyLlama)
│
▼
Governance Log (audit.jsonl)
Observability (latency, tokens, hallucination flag)

## Stack
- **FastAPI** — REST API layer
- **ChromaDB** — Vector store (persistent)
- **sentence-transformers** — all-MiniLM-L6-v2 embeddings
- **Ollama + TinyLlama** — Local LLM inference
- **Docker + Docker Compose** — Containerization

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| POST | /ingest | Ingest docs into vector store |
| POST | /query?q= | RAG query with observability |

## Quick Start
```bash
# Start Ollama
ollama serve

# Run locally
source venv/bin/activate
uvicorn app.main:app --reload

# Or run with Docker
docker compose up --build
```

## Observability
Every query returns:
- `latency_ms` — response time
- `token_count` — response tokens
- `hallucination_flagged` — grounding check

## Governance
Every request is logged to `logs/audit.jsonl` with:
- timestamp, user_id, prompt, retrieved_chunks, response, latency_ms
- Append-only — aligned with GDPR audit trail requirements