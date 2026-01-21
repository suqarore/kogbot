import sqlite3
import os

DB_PATH = "database/kogbot.db"

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

def setup_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reaction_roles (
        message_id INTEGER,
        emoji TEXT,
        role_id INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS profanity_logs (
        user_id INTEGER,
        count INTEGER
    )
    """)

    conn.commit()
