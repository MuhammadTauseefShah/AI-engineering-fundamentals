"""
07 — Persistent Memory (SQL/SQLite)

What this teaches:
  1. Moving state from RAM to Disk (SQLAlchemy/SQLite).
  2. Thread-based conversation history (Session ID management).
  3. Why "Memory" is just "Querying History".

Commands:
  /chat <session_id> <message> -> Saves and retrieves history from SQL.
"""
import sqlite3
import json
from datetime import datetime

class SessionDB:
    """Handles persistent conversation storage."""
    def __init__(self, db_path="chat_sessions.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY,
                session_id TEXT,
                role TEXT,
                content TEXT,
                timestamp DATETIME
            )
        """)
        self.conn.commit()

    def save_message(self, session_id, role, content):
        self.conn.execute(
            "INSERT INTO messages (session_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
            (session_id, role, content, datetime.now())
        )
        self.conn.commit()

    def get_history(self, session_id):
        cursor = self.conn.execute(
            "SELECT role, content FROM messages WHERE session_id = ? ORDER BY timestamp ASC",
            (session_id,)
        )
        return [{"role": r[0], "content": r[1]} for r in cursor.fetchall()]

# --- Demo Logic ---
if __name__ == "__main__":
    db = SessionDB()
    sid = "patient-session-123"
    
    # Save a message
    db.save_message(sid, "user", "Does my chest pain require urgent care?")
    db.save_message(sid, "assistant", "Yes, please proceed to the ER immediately.")
    
    # Retrieve
    history = db.get_history(sid)
    print(f"Session {sid} History:")
    for m in history:
        print(f"  [{m['role'].upper()}]: {m['content']}")
EOF
