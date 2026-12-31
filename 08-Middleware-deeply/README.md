# Project 08 — Middleware & Safety Gateway

> **Core Engineering Truth:** Raw LLM access is dangerous. Production AI requires a **Safety Gateway** that sanitizes inputs, scrubs PII/PHI, and tracks usage/costs before a single token is generated.

## 🗺️ System Architecture (The Security Checkpoint)
```mermaid
graph LR
    User["User Request"] --> Middleware["Middleware Gateway"]
    subgraph Gateway
    Middleware --> Sanitizer["PHI Redaction / PII Scrubber"]
    Sanitizer --> Guardrail["Safety Guardrail (Harmlessness)"]
    Guardrail --> Logger["Cost & Token Auditor"]
    end
    Logger --> LLM["LLM (Gemini)"]
    LLM --> Response["Response"]
```

## 🧩 Middleware Components
| Component | Function | Why? |
| :--- | :--- | :--- |
| **Sanitizer** | PHI/PII Scrubbing | HIPAA/GDPR Compliance. |
| **Guardrails** | Input Filtering | Prevent prompt injection & harmful content. |
| **Auditor** | Cost/Token Log | Track usage for billing & performance. |

## 🏥 Medical AI Impact
* **PII/PHI Compliance:** Automatically scrubs SSNs, names, and patient IDs from clinical input before it reaches the cloud.
* **Cost Governance:** If a request exceeds a token limit, the middleware blocks it automatically.

## ⚡ Run the Middleware Demo
```bash
.venv/bin/python 08-Middleware-deeply/main.py
```
EOF
