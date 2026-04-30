import sqlite3


def save_note(note):
    conn = sqlite3.connect('data/assistant.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes(content) VALUES(?)",
        (note,)
    )

    conn.commit()
    conn.close()
