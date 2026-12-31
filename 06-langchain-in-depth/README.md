# Project 06 — Composable DAGs (LCEL / LangChain)

> **Core Engineering Truth:** Raw LLM glue code (if/else chains) is brittle. Production AI apps need **Directed Acyclic Graphs (DAGs)** that handle retries, parallel calls, and error fallbacks automatically.

## 🗺️ System Architecture (The AI Pipe)
```mermaid
graph LR
    Input["User Input"] --> Prompt["Prompt Template"]
    Prompt --> Model["LLM Node"]
    Model --> Parser["Output Parser"]
    Parser -->|Error| Fallback["Fallback/Retry Node"]
    Parser -->|Success| Output["Final Structured Output"]
```

## 🧩 Why DAGs?
| Capability | Why it matters |
| :--- | :--- |
| **Retry** | Automatically handle flaky API calls (`429`, `503`). |
| **Parallel** | Run two models at once (e.g., Gemini Flash + Gemini Pro) and compare. |
| **Fallback** | If Pro fails, drop to Flash (cost-efficiency). |
| **Modularity** | Swap the LLM node without rewriting the whole app. |

## 🏥 Medical AI Impact
* **Triage Pipeline:** `Search Guidelines` → `Pass to VLM` → `Draft Report` → `Human Reviewer`. If any step fails, the graph handles the rollback/retry, keeping the pipeline "alive."

## ⚡ Concept Run
```bash
.venv/bin/python 06-langchain-in-depth/main.py
```
EOF
