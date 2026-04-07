import sqlite3
from config import DATABASE_NAME

def init_db():
    conn = sqlite3.connect(DATABASE_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS candidates(
            name TEXT,
            similarity REAL,
            probability REAL,
            experience REAL,
            skill_match INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def insert_candidate(data):
    conn = sqlite3.connect(DATABASE_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO candidates VALUES (?,?,?,?,?)", data)
    conn.commit()
    conn.close()

def fetch_all():
    conn = sqlite3.connect(DATABASE_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM candidates ORDER BY probability DESC")
    data = c.fetchall()
    conn.close()
    return data