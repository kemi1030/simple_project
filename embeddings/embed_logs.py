import os
from sentence_transformers import SentenceTransformer
import chromadb

MODEL_NAME = "all-MiniLM-L6-v2"
EMBED_DIR = "./embeddings"
LOG_DIR = "./logs"

# Initialize
model = SentenceTransformer(MODEL_NAME)
client = chromadb.Client()
collection = client.create_collection("grafana_logs")

def chunk_and_embed():
    for fname in os.listdir(LOG_DIR):
        path = os.path.join(LOG_DIR, fname)
        with open(path) as f:
            for i, line in enumerate(f):
                emb = model.encode(line).tolist()
                collection.add(
                    documents=[line],
                    metadatas=[{"source": fname}],
                    embeddings=[emb],
                    ids=[f"{fname}-{i}"],
                )

if __name__ == "__main__":
    chunk_and_embed()
    print("Done embedding logs.")
