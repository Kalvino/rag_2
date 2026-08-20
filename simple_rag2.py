# /// script
# dependencies = [
#   "openai",
#   "numpy",
# ]
# ///
# simple_rag.py
import os
import numpy as np
from openai import OpenAI

vector_db = []

def get_embedding(text):
    np.random.seed(hash(text) % (2**32))
    return np.random.rand(1536).tolist()

def add_to_database(doc_id, text, metadata):
    embedding = get_embedding(text)
    record = {
        "id": doc_id,
        "vector": embedding,
        "text": text,
        "metadata": metadata
    }
    vector_db.append(record)
    print(f"Stored chunk from: {metadata['source']}")

def search_database(query_text, top_k=1):
    query_vector = np.array(get_embedding(query_text))
    results = []
    for record in vector_db:
        record_vector = np.array(record["vector"])
        similarity = np.dot(query_vector, record_vector) / (np.linalg.norm(query_vector) * np.linalg.norm(record_vector))
        results.append((similarity, record))
    results.sort(key=lambda x: x[0], reverse=True)
    return results[:top_k]

if __name__ == "__main__":
    print("Initializing mock Vector Storage System via uv...")
    add_to_database(
        doc_id="doc_001",
        text="The hybrid storage approach is the production standard for RAG systems. It stores embeddings and text chunks in the vector database while keeping raw PDFs in an object store like AWS S3.",
        metadata={"source": "rag_best_practices.pdf", "page": 3}
    )
    
    query = "Where should I store raw PDFs in production?"
    print(f"\nSearching for: '{query}'")
    
    search_results = search_database(query, top_k=1)
    for score, match in search_results:
        print(f"\nMatch Found (Similarity Score: {score:.4f}):")
        print(f"Text Chunk: {match['text']}")
