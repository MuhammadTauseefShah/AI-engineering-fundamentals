"""
08 — Middleware & Safety Gateway

What this teaches:
  1. The "Gateway" pattern: intercepting requests before they reach the LLM.
  2. PHI Redaction: scrubbing sensitive info (names, SSNs).
  3. Cost & Safety Guardrails: tracking tokens/latency and blocking harmful prompts.

Commands:
  /chat <input> -> Request goes through: [Sanitizer] -> [Cost Tracker] -> [LLM].
"""
import re

# Analogy: Middleware is like an airport security checkpoint.
# No unauthorized content (PHI) passes, and every passenger (request) is scanned.

class SafetyMiddleware:
    """A protective wrapper for LLM requests."""
    def __init__(self):
        self.phi_patterns = [r"\b\d{3}-\d{2}-\d{4}\b"] # SSN example

    def sanitize(self, text: str) -> str:
        """Scrub PHI."""
        for pattern in self.phi_patterns:
            text = re.sub(pattern, "[REDACTED_PHI]", text)
        return text

    def log_request(self, text: str):
        """Log for observability & cost tracking."""
        print(f"[Audit Log] Request received. Length: {len(text)}")

    def run_check(self, text: str) -> str:
        self.log_request(text)
        return self.sanitize(text)

# --- Demo Logic ---
if __name__ == "__main__":
    mw = SafetyMiddleware()
    user_prompt = "Patient SSN is 123-45-6789. Please analyze."
    
    clean_prompt = mw.run_check(user_prompt)
    print(f"Original: {user_prompt}")
    print(f"Cleaned:  {clean_prompt}")
EOF
