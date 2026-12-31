"""
09 — Stateful Cyclic Graph (LangGraph-style)

What this teaches:
  1. The State Machine: Beyond linear chains, we build graphs with cycles.
  2. Human-in-the-loop (HITL): Interruption points for physician verification.
  3. Cyclic Logic: AI that can iterate/retry until a state condition is met.
"""

class State:
    def __init__(self, notes: str):
        self.notes = notes
        self.is_verified = False

def triage_node(state: State) -> str:
    print("Agent: Triage analysis in progress...")
    # Simulate decision logic
    return "review"

def human_review_node(state: State) -> str:
    print("Agent: Waiting for physician override...")
    # Simulation: Physician approves the triage
    state.is_verified = True
    return "end"

# Simple State Machine Simulation
def run_agent():
    state = State("Chest pain, 50yr male")
    graph = {
        "triage": triage_node,
        "review": human_review_node
    }
    
    current_node = "triage"
    while current_node != "end":
        next_node = graph[current_node](state)
        current_node = next_node
    
    print(f"Final State: Verified={state.is_verified}")

if __name__ == "__main__":
    run_agent()
"""
Analogy: Projects 01-08 were a 'conveyor belt' (linear). 
Project 09 is a 'roundabout' (cyclic), where the AI stays in a loop 
until a human supervisor clicks 'Approve'.
"""
EOF
