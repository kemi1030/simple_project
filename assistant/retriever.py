import chromadb
from assistant.config import VECTOR_DB_PATH

client = chromadb.Client(settings={"persist_directory": VECTOR_DB_PATH})
collection = client.get_collection("grafana_logs")

def retrieve(query: str, k: int = 3):
    results = collection.query(
        query_texts=[query],
        n_results=k
    )
    # returns list of log snippets
    return [doc for doc in results["documents"][0]]
