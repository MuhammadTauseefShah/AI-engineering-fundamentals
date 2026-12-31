# Project 05 — ReAct Agent (Tool Calling)

> **Core Engineering Truth:** An LLM that only "talks" is a chatbot. An LLM that "calls tools" is an **Agent**. By registering Python functions (tools) with the model, we enable autonomous execution of real-world tasks.

## 🗺️ The ReAct Loop (Reason-Act-Observe)
```mermaid
graph TD
    User["User Query"] --> LLM["LLM (Reasoning Engine)"]
    LLM --> Decision{"Decide: Answer or Call Tool?"}
    Decision -->|Answer| Final["Final Answer"]
    Decision -->|Call Tool| Action["Execute Tool (Python Code)"]
    Action --> Observation["Observation (Tool Result)"]
    Observation --> LLM
```

## 🧩 Agent Anatomy
| Component | Function | Why? |
| :--- | :--- | :--- |
| **Tool Registry** | Python Functions | Exposes capabilities (weather, calculators, SQL) to LLM. |
| **ReAct Loop** | Thought -> Act -> Observe | Enables error correction and multi-step reasoning. |
| **System Prompt** | Tool definitions | Guides the model on *how* to use the provided tools. |

## 🏥 Medical AI Impact
* **Autonomous Triage:** Agent calls a DB tool to check patient history, then a calculator tool to risk-score the patient.
* **Research Assistant:** Agent queries PubMed API, summarizes papers, and creates a report.
* **Error Prevention:** The agent can "double-check" its own reasoning by running a verification tool (e.g., a simple Python sanity-check calculator).

## ⚡ Run the Agent
```bash
.venv/bin/python 05-AI-agent-with-tools/main.py
```
EOF
