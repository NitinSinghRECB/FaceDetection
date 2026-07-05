import sqlite3
import os

# Absolute path to database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "crowd_data.db")


def init_db():
    conn = sqlite3.connect("crowd_data.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS crowd_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp REAL,
            people INTEGER,
            level TEXT
        )
    """)
    conn.commit()
    return conn

def log_data(conn, timestamp, people, level):
    c = conn.cursor()
    c.execute(
        "INSERT INTO crowd_log (timestamp, people, level) VALUES (?,?,?)",
        (timestamp, people, level)
    )
    conn.commit()
