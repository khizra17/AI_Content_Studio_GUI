# history_db.py
import sqlite3
import datetime
from typing import List, Dict

DB_PATH = "ai_content_history.db"

class HistoryDB:
    def __init__(self, db_path: str = DB_PATH):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        cur = self.conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            content_type TEXT,
            tone TEXT,
            language TEXT,
            prompt TEXT,
            response TEXT
        )
        """)
        self.conn.commit()

    def add(self, content_type: str, tone: str, language: str, prompt: str, response: str):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO history (timestamp, content_type, tone, language, prompt, response) VALUES (?, ?, ?, ?, ?, ?)",
            (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), content_type, tone, language, prompt, response)
        )
        self.conn.commit()

    def list_recent(self, limit: int = 50) -> List[Dict]:
        cur = self.conn.cursor()
        cur.execute("SELECT id, timestamp, content_type, tone, language, prompt, response FROM history ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        results = []
        for r in rows:
            results.append({
                "id": r[0],
                "timestamp": r[1],
                "content_type": r[2],
                "tone": r[3],
                "language": r[4],
                "prompt": r[5],
                "response": r[6]
            })
        return results

    def close(self):
        self.conn.close()
