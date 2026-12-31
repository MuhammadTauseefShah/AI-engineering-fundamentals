"""
03 — Embeddings & Semantic Search (From Scratch, Multimodal-Ready)

What this teaches:
  1. The "Vector" representation: turning text/image into a list of floats.
  2. Cosine Similarity: how machines "measure" meaning (not matching words).
  3. Building a minimal in-memory Vector DB from scratch.

Commands:
  /index <text> -> Add a new piece of clinical knowledge
  /search <query> -> Find the most semantically related information
"""
import numpy as np
from typing import List, Dict

class SimpleVectorDB:
    """A minimal, from-scratch vector store."""
    def __init__(self):
        self.vectors: List[np.ndarray] = []
        self.metadata: List[str] = []

    def add(self, text: str, vector: List[float]):
        self.vectors.append(np.array(vector))
        self.metadata.append(text)

    def search(self, query_vector: List[float], top_k: int = 2) -> List[Dict]:
        query_vec = np.array(query_vector)
        # Cosine similarity logic: (A dot B) / (norm(A) * norm(B))
        similarities = [
            np.dot(query_vec, v) / (np.linalg.norm(query_vec) * np.linalg.norm(v))
            for v in self.vectors
        ]
        indices = np.argsort(similarities)[::-1][:top_k]
        return [{"text": self.metadata[i], "score": similarities[i]} for i in indices]

# --- Demo Logic ---
if __name__ == "__main__":
    db = SimpleVectorDB()
    # Analogy: Representing concepts as coordinates in a multi-dimensional "Idea Space"
    db.add("Patient presents with severe chest pain.", [0.9, 0.1, 0.0])
    db.add("The patient is routine for a follow-up.", [0.1, 0.8, 0.2])
    
    query = [0.8, 0.2, 0.0]  # Close to the chest pain vector
    results = db.search(query)
    
    print(f"Query vector: {query}")
    for r in results:
        print(f"Found: '{r['text']}' (Score: {r['score']:.4f})")
EOF
