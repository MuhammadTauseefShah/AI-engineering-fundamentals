# Project 09 — Stateful Cyclic Graphs (LangGraph)

> **Core Engineering Truth:** Linear pipelines (A→B→C) fail in complex clinical scenarios. You need **Cyclic Graphs** that can loop, backtrack, and pause for human approval.

## 🗺️ System Architecture (The Loop)
```mermaid
graph TD
    Start["Start"] --> Triage["Triage Node"]
    Triage --> Review{"Physician Review Required?"}
    Review -->|No| End["End"]
    Review -->|Yes| Human["Human-in-the-Loop Interrupt"]
    Human --> Triage
```

## 🧩 The Cyclic Logic
| Feature | Importance |
| :--- | :--- |
| **Loops** | AI can refine its own output based on new findings. |
| **Interruptions** | Pause the graph until a human approves the triage decision. |
| **State** | Shared data (the patient's clinical state) passed between nodes. |

## 🏥 Medical AI Impact
* **Safety First:** A clinical triage model is inherently unsafe if fully autonomous. The cyclic graph allows the AI to "draft" the triage, then loop back or pause until a physician signs off on the suggestion.

## ⚡ Run the Agent Simulation
```bash
.venv/bin/python 09-Agent-with-LangGraph/main.py
```
EOF
