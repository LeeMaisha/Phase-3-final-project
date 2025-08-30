import sqlite3

def init_db():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS member (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS book (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS suggestion (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        suggested_by INTEGER,
        FOREIGN KEY (suggested_by) REFERENCES member(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vote (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        member_id INTEGER,
        suggestion_id INTEGER,
        UNIQUE(member_id, suggestion_id),
        FOREIGN KEY (member_id) REFERENCES member(id),
        FOREIGN KEY (suggestion_id) REFERENCES suggestion(id)
    )
    """)

    conn.commit()
    conn.close()