import os
import chromadb
from sentence_transformers import SentenceTransformer

DOCS_PATH = "data/sample_docs"
VECTOR_STORE_PATH = "vector_store"
COLLECTION_NAME = "rag_docs"
EMBED_MODEL = "all-MiniLM-L6-v2"

embedder = SentenceTransformer(EMBED_MODEL)
client = chromadb.PersistentClient(path=VECTOR_STORE_PATH)
collection = client.get_or_create_collection(COLLECTION_NAME)


def ingest_docs():
    docs, ids, embeddings = [], [], []
    for fname in os.listdir(DOCS_PATH):
        if fname.endswith(".txt"):
            with open(os.path.join(DOCS_PATH, fname)) as f:
                for i, line in enumerate(f):
                    line = line.strip()
                    if line:
                        docs.append(line)
                        ids.append(f"{fname}_{i}")
                        embeddings.append(embedder.encode(line).tolist())
    collection.upsert(documents=docs, ids=ids, embeddings=embeddings)
    return {"ingested": len(docs)}


def retrieve(query: str, top_k: int = 3):
    q_embedding = embedder.encode(query).tolist()
    results = collection.query(query_embeddings=[q_embedding], n_results=top_k)
    return results["documents"][0]