# Project 02 — Structured Clinical Triage (Pydantic)

> **Engineering Bottleneck:** In Project 01, we output open-ended text. In production, downstream systems (databases, medical records, SMS dispatchers) cannot "read" human sentences. They need **types, schemas, and structure**. This project enforces machine-readability using Pydantic + Gemini Structured Outputs.

---

## 🗺️ System Architecture

```mermaid
flowchart LR
    Input["👤 Clinical Notes (Text)"] --> Client["TriageClient (Gemini SDK)"]
    Client -->|Strict Pydantic Schema| Config["GenerateContentConfig(response_schema=TriageResult)"]
    Config --> API["Gemini API (Structured Mode)"]
    API -->|Valid JSON| Pydantic["TriageResult.model_validate_json()"]
    Pydantic --> UI["Structured Terminal Output"]
```

## 🧩 The Contract (TriageResult)

| Field | Type | Description |
| :--- | :--- | :--- |
| `priority` | `emergency/urgent/routine` | The critical routing decision |
| `category` | `str` | Clinical department mapping |
| `summary` | `str` | Concise clinical summary |
| `recommendation` | `str` | Immediate next action |

---

## 🧪 Quick Start

```bash
# Setup
cp 01-Chatbot-from-scratch/.env.example 02-text-classification/.env
# Add GEMINI_API_KEY...

# Run
.venv/bin/python 02-text-classification/main.py
```

## 🧠 Why This Matters (Council of Mentors)

*   **Karpathy Lens:** Stop "prompting" for JSON. Use the SDK's native `response_schema` feature to guarantee the model's output satisfies the Pydantic type definition.
*   **Fei-Fei Li Lens:** This is the foundation of **Clinical Triage Classification**. Without structured outputs, you cannot reliably trigger automated alerts for "Emergency" patients.
*   **Yann LeCun Lens:** Structured outputs are a form of **constraint-based representation**. By limiting the output space, we reduce hallucination in the classification layer.
EOF
