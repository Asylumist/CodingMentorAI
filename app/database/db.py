import sqlite3

DB = "mentor.db"


def get_connection():
    return sqlite3.connect(DB)


def init_db():
    conn = get_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        type TEXT,

        input TEXT,

        output TEXT,

        created TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()