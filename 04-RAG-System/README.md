# Project 04 — RAG System (Grounded Generation)

> **Core Engineering Truth:** LLMs hallucinate because they are trained on static data. RAG (Retrieval-Augmented Generation) forces the model to look at a "textbook" (your vector store) before it answers. This is the ** #1 pattern for production Medical AI**.

## 🗺️ System Architecture (The Grounding Pipeline)
```mermaid
graph TD
    User["User Query"] --> Retriever["Semantic Search (Proj 03)"]
    Retriever --> DB[("Vector DB")]
    DB --> Context["Top-K Context Chunks"]
    Context --> SystemPrompt["System Prompt: 'Answer using only this context'"]
    SystemPrompt --> LLM["LLM (Gemini 2.5)"]
    LLM --> Answer["Grounded Response with Citations"]
```

## 🧩 The Grounding Components
| Component | Function | Why? |
| :--- | :--- | :--- |
| **Retrieval** | `Vector DB Search` | Fetch only relevant clinical facts. |
| **Augmentation** | Context Injection | Append facts to the prompt for the LLM. |
| **Generation** | Gemini 2.5 Flash | Synthesize the facts into a helpful response. |

## 🏥 Why Medical AI Needs RAG
*   **Compliance:** You can show the LLM the exact clinical guideline it used.
*   **Hallucination Control:** If it's not in the retrieved documents, the model can (and should) refuse to answer.
*   **Updatability:** Update your clinical documents in the vector DB; the model becomes "smarter" instantly without retraining.

## ⚡ Run the Pipeline
```bash
.venv/bin/python 04-RAG-System/main.py
```
EOF
