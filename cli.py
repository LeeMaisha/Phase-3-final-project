import sqlite3

def init_db():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()


