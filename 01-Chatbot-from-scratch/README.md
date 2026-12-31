<div align="center">

<!-- Animated Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e3a8a,100:06b6d4&height=180&section=header&text=01%20%E2%80%94%20Chatbot%20from%20Scratch&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=40&desc=Stateless%20API%20to%20Stateful%20Multimodal%20Streaming%20Chat&descAlignY=64&descSize=16" width="100%" alt="Project 01 Banner" />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=2600&pause=900&color=38BDF8&center=true&vCenter=true&width=720&lines=Raw+google-genai+SDK+%E2%80%A2+Zero+Heavy+Frameworks;Text+%2B+Image+Multimodal+Parts+(X-ray+%2F+Photo+Ready);Live+Streaming+TTFT+%2B+Token+Usage+Telemetry;Swappable+GeminiClient+%E2%86%92+MedLens+Foundation" alt="Project 01 Highlights" />
</a>

<br/>

<p>
  <img src="https://img.shields.io/badge/Project-01%20of%2010-06b6d4?style=for-the-badge" alt="Project 01" />
  <img src="https://img.shields.io/badge/Level-Beginner-22c55e?style=for-the-badge" alt="Beginner" />
  <img src="https://img.shields.io/badge/Model-Gemini%202.5%20Flash-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini" />
  <img src="https://img.shields.io/badge/Multimodal-Text%20%2B%20Image-7c3aed?style=for-the-badge" alt="Multimodal" />
  <img src="https://img.shields.io/badge/Streaming-Low%20TTFT-0f766e?style=for-the-badge" alt="Streaming" />
</p>
</div>

---

> **Core Engineering Truth:** LLMs have **zero built-in memory**. This project builds the thin, transparent **stateful shell** around a stateless API using pure Python — showing every message, role, multimodal `part`, token bill, and latency metric on the wire.

## 🗺️ System Architecture
```mermaid
flowchart TD
    U(["👤 User Input"]) --> CMD{"Command?"}
    CMD -->|"/history"| HIST["X-Ray Payload View"]
    CMD -->|"/clear"| CLR["history.clear()"]
    CMD -->|"/exit"| EXIT(["Exit Loop"])
    CMD -->|"Chat Message"| BUILD["build_user_message()<br/>(Multimodal Part Builder)"]
    BUILD --> APPEND["Append to history[]<br/>(Sliding Window Trim)"]
    APPEND --> LLM["GeminiClient.stream(history)<br/>(Swappable Wrapper)"]
    LLM -->|"Chunks arrive"| OUT["stdout Stream (flush=True)"]
    LLM -->|"API Error"| ROLL["history.pop()<br/>(Maintain State Alternation)"]
    LLM -->|"Done"| MET["Telemetry: TTFT | Tokens"]
```

## 🧩 Engineering Anatomy
| Component | What It Does | Why? |
| :-: | :--- | :--- |
| `GeminiClient` | Thin SDK wrapper | Portability (Swap Gemini for Ollama) |
| `types.Part[]` | Multimodal packing | Handles images & text in one request |
| `trim_history()` | Sliding window | Enforce token budgets ($O(N^2)$ constraint) |
| `flush=True` | Stream latency | Minimize Time-To-First-Token (TTFT) |

## 🚀 Quick Start
1. `cp .env.example .env` (Add your API key)
2. `.venv/bin/python main.py`
EOF
