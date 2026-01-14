import sqlite3
from datetime import datetime

DB_NAME = "selena_memory.db"

# -------------------------------------------------
# VERİTABANI BAŞLAT
# -------------------------------------------------

def init_memory():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# -------------------------------------------------
# HAFIZAYA YAZ
# -------------------------------------------------

def save_memory(role: str, content: str):
    if not content:
        return

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO memory (timestamp, role, content) VALUES (?, ?, ?)",
        (datetime.now().isoformat(), role, content)
    )
    conn.commit()
    conn.close()

# -------------------------------------------------
# SON HAFIZAYI GETİR
# -------------------------------------------------

def get_recent_memory(limit: int = 5):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        SELECT role, content FROM memory
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    rows = cur.fetchall()
    conn.close()

    # Kronolojik sıraya çevir
    return rows[::-1]

# -------------------------------------------------
# GELİŞTİRME / DEBUG
# -------------------------------------------------

def clear_memory():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM memory")
    conn.commit()
    conn.close()