import sqlite3
from pathlib import Path

DB_PATH = Path("data/bot.db")

def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER NOT NULL,
                symbol TEXT NOT NULL,
                target_price REAL NOT NULL
            )
        """)
        conn.commit()

def add_alert(chat_id, symbol, target_price):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO alerts (chat_id, symbol, target_price) VALUES (?, ?, ?)",
            (chat_id, symbol.upper(), float(target_price))
        )
        conn.commit()
        return {
            "id": cur.lastrowid,
            "chat_id": chat_id,
            "symbol": symbol.upper(),
            "target_price": float(target_price),
        }

def get_by_chat(chat_id):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, chat_id, symbol, target_price FROM alerts WHERE chat_id = ? ORDER BY id",
            (chat_id,)
        ).fetchall()
        return [dict(r) for r in rows]

def get_all():
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, chat_id, symbol, target_price FROM alerts ORDER BY id"
        ).fetchall()
        return [dict(r) for r in rows]

def delete_alert(alert_id, chat_id):
    with get_conn() as conn:
        cur = conn.execute(
            "DELETE FROM alerts WHERE id = ? AND chat_id = ?",
            (alert_id, chat_id)
        )
        conn.commit()
        return cur.rowcount > 0

def remove_alert_by_id(alert_id):
    with get_conn() as conn:
        conn.execute("DELETE FROM alerts WHERE id = ?", (alert_id,))
        conn.commit()