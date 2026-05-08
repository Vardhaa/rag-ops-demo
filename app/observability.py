import time


def count_tokens(text: str) -> int:
    # Simple whitespace tokenizer — good enough for demo
    return len(text.split())


def is_hallucination(response: str, chunks: list) -> bool:
    # Flag if response shares no keywords with retrieved chunks
    chunk_words = set(" ".join(chunks).lower().split())
    response_words = set(response.lower().split())
    overlap = chunk_words & response_words
    return len(overlap) < 3


class RequestTracker:
    def __init__(self):
        self.start_time = None

    def start(self):
        self.start_time = time.time()

    def stop(self) -> float:
        return round((time.time() - self.start_time) * 1000, 2)