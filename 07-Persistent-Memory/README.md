# Project 07 — Persistent Memory (SQL Backed)

> **Core Engineering Truth:** RAM is transient. In production, a chatbot must survive server restarts. **Persistence is simply the ability to query your past state from a database (SQL/Postgres) using a Session ID.**

## 🗺️ System Architecture (The State Machine)
```mermaid
graph LR
    User["User Input"] --> API["FastAPI / Chat Service"]
    API --> Save["SQL: INSERT INTO messages"]
    API --> Fetch["SQL: SELECT * WHERE session_id"]
    Fetch --> Prompt["System Prompt (Context Injection)"]
    Prompt --> LLM["LLM (Gemini)"]
    LLM --> Append["Save AI Reply to SQL"]
```

## 🧩 The Database Schema (SQL)
| Column | Purpose |
| :--- | :--- |
| `session_id` | Unique ID for the patient/user. |
| `role` | `user` or `model`. |
| `content` | The actual chat text. |
| `timestamp` | For chronological reordering. |

## 🏥 Medical AI Impact
*   **Continuity of Care:** A doctor needs to see the history of a patient's interactions, not just the last message.
*   **Auditability:** Every interaction is stored in a database, making it possible to review clinical advice for compliance.

## ⚡ Run the Persistence Demo
```bash
.venv/bin/python 07-Persistent-Memory/main.py
```
EOF
