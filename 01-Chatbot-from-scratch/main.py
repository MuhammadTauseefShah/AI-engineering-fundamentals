"""
01 — Chatbot from Scratch (Text + Multimodal Ready, Google Gemini)
"""
import os
import sys
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
SYSTEM_INSTRUCTION = "You are a concise, technically sharp AI engineering mentor."
MAX_HISTORY_MESSAGES = 20
DEFAULT_MODEL = "gemini-2.5-flash"

class GeminiClient:
    def __init__(self, api_key, model, system_instruction):
        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.system_instruction = system_instruction

    def stream(self, history):
        config = types.GenerateContentConfig(system_instruction=self.system_instruction, temperature=0.7)
        start_time = time.perf_counter()
        ttft_ms = None
        chunks = []
        response_stream = self.client.models.generate_content_stream(model=self.model, contents=history, config=config)
        for chunk in response_stream:
            if chunk.text:
                if ttft_ms is None: ttft_ms = (time.perf_counter() - start_time) * 1000
                print(chunk.text, end="", flush=True)
                chunks.append(chunk.text)
        print()
        return "".join(chunks), ttft_ms, None, None

def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY missing", file=sys.stderr)
        sys.exit(1)
    llm = GeminiClient(api_key, os.getenv("GEMINI_MODEL", DEFAULT_MODEL), SYSTEM_INSTRUCTION)
    history = []
    print("Gemini Chatbot Ready. Type /exit to quit.")
    while True:
        user_input = input("You: ").strip()
        if user_input in {"/exit", "exit"}: break
        history.append(types.Content(role="user", parts=[types.Part.from_text(text=user_input)]))
        print("Assistant: ", end="", flush=True)
        try:
            reply_text, _, _, _ = llm.stream(history)
            history.append(types.Content(role="model", parts=[types.Part.from_text(text=reply_text)]))
        except Exception as e:
            print(f"\n[API Error] {e}")
            history.pop()

if __name__ == "__main__":
    main()
