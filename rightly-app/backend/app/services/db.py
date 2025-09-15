import sqlite3

def init_db():
    conn = sqlite3.connect("quizzes.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quizzes (
            id INTEGER PRIMARY KEY,
            question TEXT,
            options TEXT,
            correct_answer TEXT
        )
    """)
    cursor.execute("""
        INSERT OR REPLACE INTO quizzes (id, question, options, correct_answer)
        VALUES (1, 'Within how many hours must an arrested person be produced before a magistrate?',
                '12 hours|24 hours|48 hours|72 hours', '24 hours')
    """)
    conn.commit()
    conn.close()