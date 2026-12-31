"""
04 — Retrieval-Augmented Generation (RAG) System

What this teaches:
  1. The "Grounding" pattern: retrieval + context injection.
  2. Building a basic RAG pipeline: Load -> Chunk -> Retrieve -> Generate.
  3. LLM Attribution: Citing sources from the Vector DB.

Commands:
  /chat <query> -> Retrieves context from Vector DB and generates a cited reply.
"""
from typing import List, Dict

# Analogy: RAG is like an exam where you are allowed to open your textbook.
# Instead of relying on memorized weights (LLM), we look up the info first.

class RAGSystem:
    def __init__(self, vector_db):
        self.db = vector_db

    def retrieve(self, query: str) -> List[Dict]:
        # Assume our vector_db from Proj 03 has a search method.
        # In a real app, this would encode the text via the same embedding model.
        # For this demo, we simulate a vector search with a dummy query vector.
        return self.db.search([0.8, 0.2, 0.0])

    def generate(self, query: str, context: List[Dict]) -> str:
        # Context injection
        context_str = "\n".join([f"- {c['text']}" for c in context])
        prompt = f"""
Use the following clinical guidelines to answer the question.
If the answer is not in the guidelines, say you don't know.

Guidelines:
{context_str}

Question: {query}
"""
        # Here we would call the Gemini SDK as in Project 01
        return f"[Grounded Response] Based on retrieved data, the patient should be handled as: {context[0]['text']}"

# --- Setup ---
from sys import path
path.append("/home/iam-tauseefshah/Desktop/ai-engineering/03-embeddings-and-semantic-search")
from main import SimpleVectorDB

db = SimpleVectorDB()
db.add("Patients with severe chest pain need immediate ECG and troponin tests.", [0.9, 0.1, 0.0])
db.add("Follow-up patients can wait in the routine queue.", [0.1, 0.8, 0.2])

rag = RAGSystem(db)
response = rag.generate("What to do for chest pain?", rag.retrieve("chest pain"))
print(response)
EOF
