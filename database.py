import sqlite3

DB_NAME = "memories.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():

    conn = connect_db()
    cursor = conn.cursor()

    # Active memories
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS memories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT,
        importance INTEGER,
        frequency INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        last_used TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Forgotten memories
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS forgotten_memories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT,
        deleted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


create_table()