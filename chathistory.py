import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT,
            role TEXT,
            message TEXT,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Chat history database ready!")

def save_message(session_id, role, message):
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO chat_history (session_id, role, message, timestamp)
        VALUES (?, ?, ?, ?)
    """, (session_id, role, message, str(datetime.now())))
    conn.commit()
    conn.close()

def get_history(session_id):
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT role, message FROM chat_history
        WHERE session_id = ?
        ORDER BY timestamp
    """, (session_id,))
    rows = cursor.fetchall()
    conn.close()
    return [{"role": row[0], "message": row[1]} for row in rows]

def clear_history(session_id):
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM chat_history WHERE session_id = ?", (session_id,))
    conn.commit()
    conn.close()
    print("✅ Chat history cleared!")