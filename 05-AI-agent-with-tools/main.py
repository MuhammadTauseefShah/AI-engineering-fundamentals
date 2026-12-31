"""
05 — ReAct Tool-Calling Agent

What this teaches:
  1. The Agent Loop: Thought → Action → Observation → Repeat.
  2. Native Tool Calling: Registering Python functions as tools for the LLM.
  3. LLM-as-a-Reasoning-Engine: Letting the LLM decide when/what to call.

Commands:
  /run <query> -> The agent will decide which tool to call to answer.
"""
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# Step 1: Define Tools (The "Arms" of the Agent)
def get_weather(city: str) -> str:
    """Gets current weather for a city."""
    return f"The weather in {city} is sunny and 25°C."

def calculate_bmi(weight: float, height: float) -> str:
    """Calculates BMI from weight (kg) and height (m)."""
    bmi = weight / (height ** 2)
    return f"BMI is {bmi:.2f}"

# Step 2: Agent Engine
class ReActAgent:
    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)
        # Register functions as tools
        self.tools = [get_weather, calculate_bmi]

    def run(self, user_query: str):
        print(f"Querying: {user_query}...")
        
        # In Gemini SDK, tools are registered in the config
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_query,
            config=types.GenerateContentConfig(
                tools=self.tools,
            ),
        )
        
        # The SDK handles the tool calling loop internally for convenience
        print(f"Response: {response.text}")

# --- Setup ---
if __name__ == "__main__":
    agent = ReActAgent(os.getenv("GEMINI_API_KEY"))
    agent.run("What's the weather in London?")
    agent.run("My weight is 70kg and height is 1.75m, what's my BMI?")
EOF
