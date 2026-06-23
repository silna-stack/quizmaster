import sqlite3

conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    option1 TEXT NOT NULL,
    option2 TEXT NOT NULL,
    option3 TEXT NOT NULL,
    option4 TEXT NOT NULL,
    answer TEXT NOT NULL
)
""")

questions = [
    (
        "What does HTML stand for?",
        "Hyper Text Markup Language",
        "High Text Machine Language",
        "Hyper Transfer Markup Language",
        "Home Tool Markup Language",
        "Hyper Text Markup Language"
    ),
    (
        "Which language is used with Flask?",
        "Java",
        "Python",
        "C++",
        "PHP",
        "Python"
    ),
    (
        "Which database are we using?",
        "MongoDB",
        "MySQL",
        "SQLite",
        "PostgreSQL",
        "SQLite"
    )
]

cursor.executemany("""
INSERT INTO questions
(question, option1, option2, option3, option4, answer)
VALUES (?, ?, ?, ?, ?, ?)
""", questions)

conn.commit()
conn.close()

print("Questions Added!")
