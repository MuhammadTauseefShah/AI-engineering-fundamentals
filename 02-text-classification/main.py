"""
02 — Structured Clinical Triage (Pydantic + Gemini Structured Outputs)

What this teaches:
  1. Moving from open-ended text to JSON-constrained outputs (Pydantic).
  2. Why unstructured chat fails in production pipelines (The "Integration Bottleneck").
  3. Designing a "Clinical Triage" model that outputs a machine-readable schema.
  4. Prompt Engineering for structured compliance.

Commands:
  /triage <clinical-notes> -> Classifies and returns structured triage JSON.
"""
import os
import sys
from typing import Literal
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# Step 1: Define the Structured Output Schema (The "Contract")
class TriageResult(BaseModel):
    priority: Literal["emergency", "urgent", "routine"] = Field(
        ..., description="Clinical priority level."
    )
    category: str = Field(..., description="Likely medical department.")
    summary: str = Field(..., description="One-sentence clinical summary.")
    recommendation: str = Field(..., description="Next step or specialist to see.")

# Step 2: Client with Structured Output capabilities
class TriageClient:
    def __init__(self, api_key: str, model: str):
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def analyze(self, clinical_notes: str) -> TriageResult:
        prompt = f"Analyze these clinical notes: {clinical_notes}"
        
        # Pydantic is passed directly to the SDK
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=TriageResult,
                system_instruction=(
                    "You are a clinical assistant. "
                    "Analyze notes and classify priority/category for hospital triage."
                ),
            ),
        )
        return TriageResult.model_validate_json(response.text)

def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("GEMINI_API_KEY not found!", file=sys.stderr)
        sys.exit(1)
        
    client = TriageClient(api_key, os.getenv("GEMINI_MODEL", "gemini-2.5-flash"))
    
    print("02 — Clinical Triage System Ready")
    while True:
        notes = input("\nEnter clinical notes (or /exit): ").strip()
        if notes in ["/exit", "exit"]: break
        
        try:
            result = client.analyze(notes)
            print("\n--- Structured Triage ---")
            print(f"Priority: {result.priority.upper()}")
            print(f"Category: {result.category}")
            print(f"Summary:  {result.summary}")
            print(f"Next:     {result.recommendation}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
EOF
