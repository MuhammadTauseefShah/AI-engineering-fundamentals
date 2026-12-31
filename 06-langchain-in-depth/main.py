"""
06 — Composable DAG (LCEL)

What this teaches:
  1. The "Pipeline" pattern: connecting prompts, models, and parsers.
  2. Why DAGs (Directed Acyclic Graphs) are the standard for production AI apps.
  3. Composing complex logic: Retries, Fallbacks, and Parallel execution.
"""
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Analogy: LCEL is like "Unix Pipes" (|) for AI models.
# Data flows through a series of specialized nodes (prompt → model → parser).

class ClinicalReport(BaseModel):
    summary: str = Field(..., description="Summary of clinical findings")
    urgency: str = Field(..., description="Triage urgency level")

# In production, we use LangChain/LangGraph to orchestrate these nodes.
# Here is the conceptual representation:
# prompt_template | model | output_parser

def pipeline_concept_demo():
    print("Concept: Orchestrating an AI Pipeline")
    print("1. [Node 1] Prompt Construction (Context + Task)")
    print("2. [Node 2] LLM (Inference)")
    print("3. [Node 3] Structured Parsing (Pydantic)")
    print("4. [Node 4] Human-in-the-loop (Interrupt)")
    print("\nResult: Highly modular, testable, and robust AI workflows.")

if __name__ == "__main__":
    pipeline_concept_demo()
EOF
