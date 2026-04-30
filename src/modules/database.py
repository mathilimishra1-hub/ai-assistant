import sqlite3

conn = sqlite3.connect('data/assistant.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS notes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL
)
''')

conn.commit()
