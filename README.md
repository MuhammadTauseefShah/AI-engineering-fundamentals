# AI Engineering Portfolio: Computer Vision & Medical AI Systems

<div align="center">

![GitHub](https://img.shields.io/badge/Status-Production--Ready-06b6d4?style=for-the-badge)
![AI Engineering](https://img.shields.io/badge/Specialization-AI--Engineering-7c3aed?style=for-the-badge)
![Medical AI](https://img.shields.io/badge/Domain-Medical--AI-22c55e?style=for-the-badge)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e3a8a,100:06b6d4&height=180&section=header&text=AI%20Engineering%20Sprint&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=40&desc=10%20Production%20Systems%20%7C%20CV%20%2B%20Agentic%20Orchestration&descAlignY=64&descSize=16" width="100%" alt="Repository Banner" />
</div>

## 🗺️ The Roadmap (10 Engineering Sprints)

| # | Project | Core Engineering Pattern | Architecture Lens |
|:-:|:---|:---|:---|
| 01 | [Chatbot](01-Chatbot-from-scratch/) | Stateful Shell | Stateless API → State Management |
| 02 | [Triage](02-text-classification/) | Structured Output | Pydantic Schema Contracts |
| 03 | [Vector Search](03-embeddings-and-semantic-search/) | Semantic Memory | Vector DBs (Idea Space) |
| 04 | [RAG](04-RAG-System/) | Grounded Gen | Context Injection |
| 05 | [Agent](05-AI-agent-with-tools/) | Tool Calling | Reason-Act-Observe Loop |
| 06 | [DAG](06-langchain-in-depth/) | Orchestration | Modular Pipelines (LCEL) |
| 07 | [Memory](07-Persistent-Memory/) | Persistence | SQLite Session Management |
| 08 | [Middleware](08-Middleware-deeply/) | Safety Gateway | PHI Scrubbing / Audit |
| 09 | [Cyclic](09-Agent-with-LangGraph/) | State Machines | HITL Feedback Loops |
| 10 | [Swarm](10-Multi-Agent-Systems/) | Multi-Agent | Specialist Orchestration |

---

## 🏗️ Master Architecture Guide (Medical AI + CV)

```mermaid
graph TD
    User["👤 Clinical User"] --> Gateway["08 Middleware (PHI Scrub)"]
    Gateway --> AgentOrchestrator["10 Multi-Agent Swarm"]
    
    subgraph "Specialist Agents"
        ImgAgent["Imaging Agent (CV)"]
        ScribeAgent["Clinical Scribe Agent"]
        ReviewAgent["Safety Guard (HITL)"]
    end
    
    AgentOrchestrator --> ImgAgent
    AgentOrchestrator --> ScribeAgent
    ScribeAgent --> ReviewAgent
    
    ReviewAgent -->|Validated| SQL["07 Persistent DB"]
    SQL --> UI["Structured Dashboard"]
```

## 🏥 Medical CV & AI Environment Setup
To build these systems, you need a robust dev environment:

1. **Python Virtual Environment:** Always isolate your dependencies.
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install google-genai pydantic numpy langchain langgraph qdrant-client
   ```
2. **API Management:** 
   - `GEMINI_API_KEY`: Required for multimodal LLM inference.
   - `PHI_REDACTION_MODE`: Enable in production (Proj 08).
3. **Computer Vision Stack:** 
   - Use `MONAI` for medical imaging (U-Net, 3D segmentation).
   - Use `ONNX Runtime` or `TensorRT` for edge medical device deployment (Proj 05+).

## 🧠 Engineering Philosophy (The Three Lenses)
*   **Karpathy Lens:** If you can't build it in pure Python, you don't own the architecture.
*   **Fei-Fei Li Lens:** Patient-level splits, annotation quality, and explainability (`Grad-CAM`) are the metrics that define success.
*   **Yann LeCun Lens:** Intelligence needs perception (CV), world representation (embeddings), planning (Agents), and verification (Human-in-the-loop).

---
<div align="center">
  <sub><sup>Built with rigorous standards for AI Engineering excellence.</sup></sub>
</div>
