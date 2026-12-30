<div align="center">

<!-- Animated Wave Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e3a8a,100:06b6d4&height=210&section=header&text=AI%20%26%20LLM%20Engineering%20Journey&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=From%20a%20Bare-Bones%20Chatbot%20to%20Production%20Multi-Agent%20Systems&descAlignY=60&descSize=17" width="100%" alt="AI & LLM Engineering Journey Banner" />

<!-- Animated Typing SVG -->
<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=760&lines=01+Chatbot+from+Scratch+%E2%86%92+04+RAG+System;05+Tool-Calling+Agents+%E2%86%92+06+LangChain+in+Depth;07+Persistent+Memory+%E2%86%92+08+Deep+Middleware;09+LangGraph+Agents+%E2%86%92+10+Multi-Agent+Systems" alt="Animated Progression Typing Banner" />
</a>

<br/>

<!-- Status & Tech Badges -->
<p>
  <img src="https://img.shields.io/badge/Projects-10%20Progressive-06b6d4?style=for-the-badge&logo=rocket&logoColor=white" alt="10 Projects" />
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11+" />
  <img src="https://img.shields.io/badge/LangChain-LCEL-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-Stateful%20Agents-312e81?style=for-the-badge&logo=graphql&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" alt="MIT License" />
  <a href="https://github.com/MuhammadTauseefShah/AI-engineering-projects"><img src="https://img.shields.io/github/stars/MuhammadTauseefShah/AI-engineering-projects?style=for-the-badge&color=f59e0b&logo=github" alt="GitHub Stars" /></a>
</p>

<p>
  <img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI" />
  <img src="https://img.shields.io/badge/Google%20Gemini-4285F4?style=flat-square&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/Anthropic-191919?style=flat-square&logo=anthropic&logoColor=white" alt="Anthropic" />
  <img src="https://img.shields.io/badge/FAISS%20%2F%20Chroma-0f766e?style=flat-square" alt="FAISS / Chroma" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/SQLite%20%2F%20Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="SQLite / Redis" />
  <img src="https://img.shields.io/badge/uv-Fast%20Installs-DE5FE9?style=flat-square" alt="uv" />
</p>

</div>

<br/>

> **A hands-on, chronological engineering roadmap** covering **10 progressive projects** — starting from a raw <mark>stateless LLM chatbot</mark> and evolving step by step into <mark>production-grade multi-agent systems</mark> with *semantic search*, *retrieval-augmented generation (RAG)*, *tool execution*, *persistent memory*, *middleware guardrails*, and *stateful graph orchestration*.

---

## 🧭 Table of Contents

- [Chronological Architecture Map](#-chronological-architecture-map)
- [Quick Comparison Matrix](#-quick-comparison-matrix)
- [Global Setup & Prerequisites](#-global-setup--prerequisites)
- [Detailed Project Breakdown (01 → 10)](#-detailed-project-breakdown-01--10)
  - [01-Chatbot-from-scratch](#01-chatbot-from-scratch)
  - [02-text-classification](#02-text-classification)
  - [03-embeddings-and-semantic-search](#03-embeddings-and-semantic-search)
  - [04-RAG-System](#04-rag-system)
  - [05-AI-agent-with-tools](#05-ai-agent-with-tools)
  - [06-langchain-in-depth](#06-langchain-in-depth)
  - [07-Persistent-Memory](#07-persistent-memory)
  - [08-Middleware-deeply](#08-middleware-deeply)
  - [09-Agent-with-LangGraph](#09-agent-with-langgraph)
  - [10-Multi-Agent-Systems](#10-multi-agent-systems)
- [Troubleshooting & Common Gotchas](#-troubleshooting--common-gotchas)
- [Contributing & License](#-contributing--license)

---

## 🗺️ Chronological Architecture Map

Each folder **builds directly on the limitations** discovered in the previous one. Notice how *every new layer* solves a concrete engineering bottleneck:

```mermaid
flowchart LR
    P1["01 Chatbot<br/>from Scratch"] --> P2["02 Text<br/>Classification"]
    P2 --> P3["03 Embeddings &<br/>Semantic Search"]
    P3 --> P4["04 RAG<br/>System"]
    P4 --> P5["05 AI Agent<br/>with Tools"]
    P5 --> P6["06 LangChain<br/>in Depth"]
    P6 --> P7["07 Persistent<br/>Memory"]
    P7 --> P8["08 Middleware<br/>Deeply"]
    P8 --> P9["09 Agent with<br/>LangGraph"]
    P9 --> P10["10 Multi-Agent<br/>Systems"]

    classDef foundation fill:#0f172a,stroke:#38bdf8,color:#f8fafc,stroke-width:2px;
    classDef retrieval fill:#1e3a8a,stroke:#60a5fa,color:#f8fafc,stroke-width:2px;
    classDef agents fill:#0f766e,stroke:#2dd4bf,color:#f8fafc,stroke-width:2px;
    classDef prod fill:#312e81,stroke:#a78bfa,color:#f8fafc,stroke-width:2px;

    class P1,P2 foundation;
    class P3,P4 retrieval;
    class P5,P6,P7 agents;
    class P8,P9,P10 prod;
```

---

## 📊 Quick Comparison Matrix

| # | Folder Name | Primary Problem Solved | Core Concept / Stack | Level |
| :-: | :--- | :--- | :--- | :-: |
| **01** | `01-Chatbot-from-scratch` | Raw LLMs are <mark>stateless</mark> and forget prior turns | Message arrays, roles, streaming loop | Beginner |
| **02** | `02-text-classification` | Free-form text outputs are <mark>hard to parse & automate</mark> | Structured JSON, Pydantic schemas, metrics | Beginner |
| **03** | `03-embeddings-and-semantic-search` | Keyword search <mark>misses meaning & synonyms</mark> | Dense vectors, cosine similarity, FAISS/Chroma | Beginner–Int |
| **04** | `04-RAG-System` | LLMs <mark>hallucinate</mark> or lack private/fresh facts | Chunking, indexing, retrieval, grounded prompts | Intermediate |
| **05** | `05-AI-agent-with-tools` | Text-only models <mark>cannot act or verify live data</mark> | Function/tool calling, ReAct loop | Intermediate |
| **06** | `06-langchain-in-depth` | Raw glue code becomes <mark>brittle and hard to compose</mark> | LCEL, Runnables, parsers, async & callbacks | Intermediate |
| **07** | `07-Persistent-Memory` | Context disappears <mark>across restarts & long sessions</mark> | Thread checkpointers, SQLite/Redis, summarization | Int–Adv |
| **08** | `08-Middleware-deeply` | Direct LLM calls lack <mark>safety, retries & observability</mark> | Guardrails, PII redaction, rate limits, logging | Advanced |
| **09** | `09-Agent-with-LangGraph` | Linear chains fail on <mark>cycles, branching & HITL</mark> | Stateful graphs, conditional edges, interrupts | Advanced |
| **10** | `10-Multi-Agent-Systems` | One mega-agent <mark>loses focus on complex workflows</mark> | Supervisor/worker, handoffs, shared state | Expert |

---

## ⚙️ Global Setup & Prerequisites

Set up the workspace **once** before diving into any of the 10 projects. Every project follows the same <mark>clean Python virtual environment convention</mark>.

### 1. Prerequisites

- **Python**: `3.11+` recommended (*3.10 minimum*)
- **Package Manager**: `pip` or **`uv`** *(strongly recommended for blazing-fast installs)*
- **API Keys**: At least one LLM provider key (OpenAI, Google Gemini, Anthropic, Groq, or a local **Ollama** server)
- **Git**: Installed and configured on your machine

### 2. Clone the Repository

```bash
git clone https://github.com/MuhammadTauseefShah/AI-engineering-projects.git
cd AI-engineering-projects
```

### 3. Create & Activate a Virtual Environment

<details open>
<summary><b>Option A — Standard <code>venv</code></b></summary>

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate.bat
```
</details>

<details>
<summary><b>Option B — Using <code>uv</code> (Fastest)</b></summary>

```bash
uv venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
```
</details>

### 4. Configure Environment Variables

Create a `.env` file in the **repository root** (*or inside each individual project folder if running standalone*):

```env
# --- LLM Providers (configure the one(s) you use) ---
OPENAI_API_KEY="sk-..."
GEMINI_API_KEY="AIza..."
ANTHROPIC_API_KEY="sk-ant-..."

# --- Optional: Observability & Tracing ---
LANGSMITH_TRACING="true"
LANGSMITH_API_KEY="lsv2_..."
LANGSMITH_PROJECT="ai-llm-10-projects"

# --- Optional: Persistence (used in Projects 07–10) ---
DATABASE_URL="sqlite:///./memory.db"
```

> **Security Tip:** *Never commit your `.env` file.* Double-check that `.env` and `.venv/` are listed inside your root `.gitignore`.

### 5. Running Any Project

```bash
cd 01-Chatbot-from-scratch          # Replace with any folder 01–10
pip install -r requirements.txt     # Or: uv pip install -r requirements.txt
python main.py                      # Check the project's entry file (app.py / main.py)
```

---

## 🚀 Detailed Project Breakdown (01 → 10)

---

### `01-Chatbot-from-scratch`

![Level](https://img.shields.io/badge/Level-Beginner-22c55e?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Stateless%20to%20Stateful%20Chat-0284c7?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Raw%20SDK%20%2B%20Streaming-0f172a?style=flat-square)

- **What Problem It Solves:**
  Raw LLM API endpoints are **completely <mark>stateless</mark>** — every request is treated as a brand-new conversation. *Without explicit state handling*, the model cannot remember your name, follow-up questions, or prior constraints. This project builds a **minimal conversational engine from scratch** (*zero heavy frameworks*) to show exactly how chat history, roles, and streaming work under the hood.

- **Key Concepts You Master:**
  - Role-based message formatting: **`system`**, **`user`**, and **`assistant`**
  - Sliding-window / token-budget conversation history management
  - **Streaming responses** for low *time-to-first-token (TTFT)*
  - Graceful API error handling and interactive CLI exit commands

- **Setup & Run Instructions:**
  ```bash
  cd 01-Chatbot-from-scratch
  pip install -r requirements.txt   # e.g. openai / google-genai / python-dotenv
  cp .env.example .env              # Add your API key
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

1. Start the CLI chat loop and introduce yourself (*e.g., "My name is Alex and I'm building AI apps"*).
2. Ask a follow-up (*"What am I building?"*) to confirm the **message array** is being re-sent correctly.
3. Restart the script — notice that **memory vanishes**, *directly motivating Project 07*.
</details>

---

### `02-text-classification`

![Level](https://img.shields.io/badge/Level-Beginner-22c55e?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Structured%20Outputs-0284c7?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Pydantic%20%2B%20JSON%20Schema-0f172a?style=flat-square)

- **What Problem It Solves:**
  LLMs naturally return **unstructured, chatty prose**, which <mark>breaks downstream software pipelines</mark>. If you need to route support tickets, detect sentiment, or tag moderation risk automatically, you need **deterministic, schema-validated labels** (*not paragraphs*). This project turns natural language into *reliable, machine-readable JSON classifications*.

- **Key Concepts You Master:**
  - **Zero-shot** vs. **few-shot** classification prompting
  - Strict **structured outputs** using `Pydantic` / JSON Schema
  - Low-temperature deterministic inference (`temperature=0`)
  - Evaluation fundamentals: *accuracy, precision, recall, F1-score, and confusion matrices*

- **Setup & Run Instructions:**
  ```bash
  cd 02-text-classification
  pip install -r requirements.txt   # e.g. pydantic, python-dotenv, scikit-learn
  cp .env.example .env
  python main.py                    # Or run the classification notebook/script
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Feed sample texts (reviews, tickets, messages) into the classifier.
- Verify every output strictly matches the target schema (e.g., `label`, `confidence`, `reason`) with **zero markdown wrapping or extra commentary**.
</details>

---

### `03-embeddings-and-semantic-search`

![Level](https://img.shields.io/badge/Level-Beginner–Int-10b981?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Vector%20Similarity-1d4ed8?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Embeddings%20%2B%20FAISS%20%2F%20Chroma-0f172a?style=flat-square)

- **What Problem It Solves:**
  Traditional keyword search (`LIKE '%term%'`, TF-IDF, BM25) **<mark>fails when words differ even though meaning matches</mark>**. Searching for *"budget laptop"* misses a document mentioning *"affordable notebook"*. This project converts text into **dense numerical vectors (*embeddings*)** so you can search by *semantic intent* rather than exact string overlap.

- **Key Concepts You Master:**
  - Generating **text embeddings** and understanding vector dimensionality
  - Similarity math: **Cosine Similarity**, Dot Product, and Euclidean Distance
  - Storing and indexing vectors in memory or locally (**FAISS** / **ChromaDB** / NumPy)
  - Top-`k` retrieval and score thresholding (*filtering irrelevant noise*)

- **Setup & Run Instructions:**
  ```bash
  cd 03-embeddings-and-semantic-search
  pip install -r requirements.txt   # e.g. numpy, faiss-cpu / chromadb, python-dotenv
  cp .env.example .env
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

1. Index a small corpus of sample documents into embeddings.
2. Query using **paraphrased language** that shares *zero exact keywords* with the target document.
3. Confirm the semantically closest document ranks **#1** with the highest similarity score.
</details>

---

### `04-RAG-System`

![Level](https://img.shields.io/badge/Level-Intermediate-f59e0b?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Grounded%20Q%26A-1d4ed8?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Chunking%20%2B%20Vector%20DB-0f172a?style=flat-square)

- **What Problem It Solves:**
  General-purpose LLMs **<mark>hallucinate on private, niche, or up-to-date data</mark>** because they weren't trained on your PDFs, docs, or internal wikis. Fine-tuning is slow and expensive for fast-changing facts. **Retrieval-Augmented Generation (RAG)** solves this by *retrieving the exact relevant chunks at query time* and grounding the LLM's answer with **verifiable citations**.

- **Key Concepts You Master:**
  - End-to-end RAG pipeline: **`Load → Split → Embed → Store → Retrieve → Generate`**
  - **Chunking strategies**: chunk size, overlap, and recursive text splitting
  - Prompt grounding (*"Answer only from the provided context; otherwise say you don't know"*)
  - Source attribution & hallucination reduction checks

- **Setup & Run Instructions:**
  ```bash
  cd 04-RAG-System
  pip install -r requirements.txt   # e.g. pypdf, chromadb/faiss-cpu, python-dotenv
  cp .env.example .env
  # Place your sample PDFs/TXT files in ./data/ (if applicable)
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Ask a question whose answer **exists only in your local documents** → model answers accurately with cited source chunks.
- Ask a question **not covered in your documents** → model *refuses to fabricate* and states the information isn't present.
</details>

---

### `05-AI-agent-with-tools`

![Level](https://img.shields.io/badge/Level-Intermediate-f59e0b?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Tool%20Calling%20%26%20ReAct-0f766e?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Function%20Calling-0f172a?style=flat-square)

- **What Problem It Solves:**
  Even with RAG, an LLM is still **<mark>trapped inside text generation</mark>** — it cannot reliably do exact math, query live APIs, check current time, inspect files, or trigger external actions. This project introduces **Tool / Function Calling**, letting the model *decide which Python function to invoke*, receive the real output, and synthesize an accurate final answer.

- **Key Concepts You Master:**
  - Defining clean **tool schemas** (*name, description, typed arguments*)
  - The **ReAct execution loop**: *Reason → Act (Tool Call) → Observe (Tool Result) → Final Answer*
  - Handling **multi-step tool chaining** and malformed argument retries
  - Safety limits (*max iterations* to prevent infinite tool loops)

- **Setup & Run Instructions:**
  ```bash
  cd 05-AI-agent-with-tools
  pip install -r requirements.txt
  cp .env.example .env
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Ask a question requiring **live calculation or external lookup** (e.g., unit conversion, weather, database/file check).
- Inspect console logs to confirm the LLM emits a structured **tool call**, executes your real function, reads the observation, and answers with the exact result.
</details>

---

### `06-langchain-in-depth`

![Level](https://img.shields.io/badge/Level-Intermediate-f59e0b?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Composable%20Pipelines-0f766e?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-LangChain%20%2B%20LCEL-0f172a?style=flat-square)

- **What Problem It Solves:**
  By Project 05, custom raw SDK glue code quickly becomes **<mark>repetitive, tightly coupled, and hard to swap across providers</mark>**. Switching models, chaining prompts, parsing outputs, or adding streaming requires rewriting boilerplate everywhere. This project dives deep into **LangChain** and **LCEL (*LangChain Expression Language*)** to build *composable, reusable, provider-agnostic pipelines*.

- **Key Concepts You Master:**
  - **LCEL pipe syntax** (`prompt | llm | parser`) and the **`Runnable`** protocol
  - `RunnableParallel`, `RunnablePassthrough`, `RunnableLambda`, and branching
  - **Prompt templates**, **output parsers**, **streaming**, and **async batching** (`ainvoke` / `abatch`)
  - Callbacks, fallbacks (`with_fallbacks`), and retry policies (`with_retry`)

- **Setup & Run Instructions:**
  ```bash
  cd 06-langchain-in-depth
  pip install -r requirements.txt   # e.g. langchain, langchain-core, provider packages
  cp .env.example .env
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Execute chains via `.invoke()`, `.stream()`, and `.batch()`.
- Confirm you can **swap the underlying LLM provider** with minimal changes while keeping the rest of the pipeline intact.
</details>

---

### `07-Persistent-Memory`

![Level](https://img.shields.io/badge/Level-Int–Advanced-ea580c?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Durable%20State-0f766e?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-SQLite%20%2F%20Redis%20%2F%20Checkpointers-0f172a?style=flat-square)

- **What Problem It Solves:**
  In-memory chat lists **<mark>die on every server restart</mark>** and blow past context-window limits during long conversations. Real assistants must **remember users across days, threads, and restarts** while staying fast and cost-effective. This project implements *durable, multi-session memory architectures* backed by real storage.

- **Key Concepts You Master:**
  - **Short-term memory** (*thread-scoped message state*) vs. **long-term memory** (*cross-session user facts & preferences*)
  - Storage backends: **SQLite**, **PostgreSQL**, or **Redis** keyed by `thread_id` / `user_id`
  - **Memory compression**: rolling summarization, trimming, and semantic recall
  - Preventing stale or conflicting memory injection

- **Setup & Run Instructions:**
  ```bash
  cd 07-Persistent-Memory
  pip install -r requirements.txt
  cp .env.example .env              # Ensure DATABASE_URL is configured (default SQLite)
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

1. Run a conversation under `thread_id="session-1"` and share a preference.
2. **Stop the process completely** and restart it using the same `thread_id`.
3. Ask the assistant to recall your preference — it should respond accurately from persisted storage.
</details>

---

### `08-Middleware-deeply`

![Level](https://img.shields.io/badge/Level-Advanced-dc2626?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Safety%20%26%20Reliability-312e81?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Guardrails%20%2B%20Observability-0f172a?style=flat-square)

- **What Problem It Solves:**
  Shipping a raw LLM wrapper to real users exposes your app to **<mark>prompt injections, leaked PII, runaway token bills, rate-limit crashes, and zero visibility</mark>**. Middleware wraps every model and tool call with *clean, decoupled cross-cutting layers* — separating **business logic** from **production reliability & security**.

- **Key Concepts You Master:**
  - **Before/after request interceptors** for model calls and tool executions
  - **Guardrails & safety**: input validation, prompt-injection defense, **PII redaction**
  - **Resilience**: exponential backoff retries, timeouts, rate limiting, and model fallbacks
  - **Observability**: structured latency/token/cost logging & audit trails

- **Setup & Run Instructions:**
  ```bash
  cd 08-Middleware-deeply
  pip install -r requirements.txt
  cp .env.example .env
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Send a prompt containing **mock PII** (e.g., email/phone) → confirm middleware masks or flags it *before* reaching the LLM.
- Trigger a simulated transient API failure → confirm automatic retry/fallback handles it gracefully while logging latency and token usage.
</details>

---

### `09-Agent-with-LangGraph`

![Level](https://img.shields.io/badge/Level-Advanced-dc2626?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Stateful%20Cyclic%20Graphs-312e81?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-LangGraph%20%2B%20HITL-0f172a?style=flat-square)

- **What Problem It Solves:**
  Linear chains (`A → B → C`) **<mark>break down for real agentic workflows</mark>** that need *loops, self-correction, branching, pause-and-resume, or human approval* before taking risky actions. **LangGraph** models your agent as a **stateful cyclic graph**, giving you *full deterministic control* over how state flows between reasoning steps.

- **Key Concepts You Master:**
  - **`StateGraph`**, typed state schemas, and **state reducers** (e.g., `add_messages`)
  - **Nodes**, **edges**, and **conditional routing**
  - **Checkpointing** for crash recovery and *time-travel state inspection*
  - **Human-in-the-Loop (HITL)** pauses (`interrupt`) for approving sensitive tool actions

- **Setup & Run Instructions:**
  ```bash
  cd 09-Agent-with-LangGraph
  pip install -r requirements.txt   # e.g. langgraph, langchain-core, provider packages
  cp .env.example .env
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Trace a multi-step query as it loops between **agent reasoning** and **tool execution nodes** via conditional edges.
- If HITL is enabled, pause before a sensitive action, confirm manual approval/rejection, and resume from the exact checkpoint.
</details>

---

### `10-Multi-Agent-Systems`

![Level](https://img.shields.io/badge/Level-Expert-7c3aed?style=flat-square) ![Focus](https://img.shields.io/badge/Focus-Agent%20Orchestration-312e81?style=flat-square) ![Stack](https://img.shields.io/badge/Stack-Supervisor%20%2B%20Workers-0f172a?style=flat-square)

- **What Problem It Solves:**
  Stuffing **20 tools and a giant system prompt** into a single agent leads to **<mark>context bloat, tool confusion, and degraded reasoning</mark>** on complex end-to-end tasks. **Multi-Agent Systems** apply the *single-responsibility principle* to AI: specialized agents (*researcher, coder, reviewer, supervisor*) collaborate over shared state to solve problems no single agent handles cleanly.

- **Key Concepts You Master:**
  - Orchestration topologies: **Supervisor / Worker**, **Hierarchical**, and **Swarm / Handoffs**
  - **Role specialization** with scoped prompts and dedicated toolsets
  - Shared vs. isolated **agent state** and structured handoff protocols
  - Loop termination, synthesis, and cost/latency trade-offs vs. single-agent setups

```mermaid
flowchart TB
    User(["👤 User Request"]) --> Sup["🧠 Supervisor Agent<br/>(Router & Planner)"]
    Sup --> Res["🔎 Research Agent<br/>(Web / RAG Tools)"]
    Sup --> Code["💻 Coding Agent<br/>(Analysis / Execution)"]
    Sup --> Rev["✅ Reviewer Agent<br/>(Quality & Guardrails)"]
    Res --> Sup
    Code --> Sup
    Rev --> Sup
    Sup --> Out(["✨ Synthesized Final Answer"])
```

- **Setup & Run Instructions:**
  ```bash
  cd 10-Multi-Agent-Systems
  pip install -r requirements.txt   # e.g. langgraph, langchain, python-dotenv
  cp .env.example .env
  python main.py
  ```

<details>
<summary><b>🔍 Expected Workflow & Verification</b></summary>

- Submit a complex multi-part task (*e.g., research a topic, analyze data, and draft a reviewed summary*).
- Observe the **Supervisor** delegating subtasks to distinct specialist agents, passing intermediate results through shared state, and returning a unified final output.
</details>

---

## 🛠️ Troubleshooting & Common Gotchas

| Issue | Likely Cause | Fix |
| :--- | :--- | :--- |
| `AuthenticationError` / `401` | Missing or unloaded `.env` file | Verify `.env` exists in the folder you run from and `load_dotenv()` is called |
| `ModuleNotFoundError` | Virtual environment not activated | Run `source .venv/bin/activate` *(Windows: `.venv\Scripts\Activate.ps1`)* and reinstall |
| `RateLimitError` / `429` | Provider quota or burst limit hit | Add retry/backoff middleware (*Project 08*) or lower concurrent batch size |
| Empty RAG answers | Chunk size too small or threshold too strict | Increase `chunk_size`/`chunk_overlap` or inspect top-`k` similarity scores |
| Infinite agent loop | Missing termination condition | Enforce `recursion_limit` (LangGraph) or `max_iterations` in your tool loop |

---

## 🤝 Contributing & License

Contributions, bug fixes, and improved examples are welcome!

1. **Fork** the repository
2. Create a feature branch (`git checkout -b feat/improve-rag-chunking`)
3. Commit your changes (`git commit -m "Improve RAG chunking overlap strategy"`)
4. Push and open a **Pull Request**

Distributed under the **MIT License**. See `LICENSE` for details.

---

<div align="center">

<!-- Animated Wave Footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,50:1e3a8a,100:0f172a&height=120&section=footer" width="100%" alt="Footer Wave" />

<sub>⭐ <i>If this chronological roadmap helped you build stronger AI systems, consider <a href="https://github.com/MuhammadTauseefShah/AI-engineering-projects">starring the repository</a>!</i> ⭐</sub>
<br/>
<sub>Built by <a href="https://github.com/MuhammadTauseefShah">Muhammad Tauseef Shah</a></sub>

</div>
