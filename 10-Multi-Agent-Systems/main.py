"""
10 — Multi-Agent Swarm Orchestration

What this teaches:
  1. Delegation: A Supervisor agent assigning tasks to specialists.
  2. Specialization: Agents with different system prompts (Imaging, Scribe, Safety).
  3. Orchestration: Managing multi-agent handover and context passing.
"""

class Agent:
    def __init__(self, name: str, task: str):
        self.name = name
        self.task = task
    
    def process(self, data: str) -> str:
        return f"[{self.name}] {self.task} on: {data}"

class Supervisor:
    def __init__(self):
        self.agents = {
            "imaging": Agent("Imaging Agent", "Detecting nodules"),
            "scribe": Agent("Clinical Scribe", "Drafting summary"),
            "safety": Agent("Safety Guard", "Verifying compliance")
        }

    def run(self, clinical_data: str):
        print(f"Supervisor received: {clinical_data}")
        # Delegation
        img_res = self.agents["imaging"].process(clinical_data)
        scribe_res = self.agents["scribe"].process(img_res)
        final_res = self.agents["safety"].process(scribe_res)
        print(f"Final Report: {final_res}")

if __name__ == "__main__":
    supervisor = Supervisor()
    supervisor.run("X-ray of patient chest.")
"""
Analogy: The Supervisor is a Medical Director. 
The Imaging Agent is a Radiologist. 
The Scribe Agent is a Medical Transcriber. 
The Safety Guard is the Risk Manager.
"""
EOF
