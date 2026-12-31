# Project 10 — Multi-Agent Swarm

> **Core Engineering Truth:** Monolithic agents get confused by complex, multi-modal tasks. Dividing labour into a **"Swarm" of specialized agents** — each with a unique system prompt, toolset, and context — is how you build reliable, large-scale AI workflows.

## 🗺️ System Architecture (The Clinical Swarm)
```mermaid
graph TD
    Super["Supervisor Agent"] -->|Delegate| Img["Imaging Agent"]
    Super -->|Delegate| Scribe["Clinical Scribe Agent"]
    Super -->|Delegate| Safety["Safety Guard Agent"]
    Img -->|Result| Super
    Scribe -->|Result| Super
    Safety -->|Final Review| Output["Final Clinical Report"]
```

## 🧩 The Specialized Agent Team
| Agent | Role | Focus |
| :--- | :--- | :--- |
| **Supervisor** | Orchestrator | Task decomposition & handoff. |
| **Imaging Agent** | Vision/CV Expert | Radiologist-level interpretation. |
| **Scribe Agent** | Documentation | Structured summary generation. |
| **Safety Guard** | Compliance Officer | PHI/Safety policy verification. |

## 🏥 Medical AI Impact
* **High-Stakes Reliability:** By isolating the "Safety Guard" agent, you guarantee that *no matter what* the Imaging Agent outputs, the safety agent reviews the final report before it reaches the physician.

## ⚡ Run the Swarm Demo
```bash
.venv/bin/python 10-Multi-Agent-Systems/main.py
```
EOF
