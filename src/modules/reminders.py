import sqlite3
from datetime import datetime

DATABASE = "data/assistant.db"


def initialize_reminders():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            reminder_time TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_reminder(task, reminder_time):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO reminders (task, reminder_time) VALUES (?, ?)",
        (task, reminder_time)
    )

    conn.commit()
    conn.close()


def get_all_reminders():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM reminders ORDER BY reminder_time")
    reminders = cursor.fetchall()

    conn.close()
    return reminders


def delete_reminder(reminder_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM reminders WHERE id = ?", (reminder_id,))

    conn.commit()
    conn.close()
