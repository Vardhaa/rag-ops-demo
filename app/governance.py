import json
import time
from pathlib import Path

LOG_FILE = "logs/audit.jsonl"
Path("logs").mkdir(exist_ok=True)


def log_audit(user_id: str, prompt: str, chunks: list, response: str, latency_ms: float):
    record = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "user_id": user_id,
        "prompt": prompt,
        "retrieved_chunks": chunks,
        "response": response,
        "latency_ms": round(latency_ms, 2)
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(record) + "\n")