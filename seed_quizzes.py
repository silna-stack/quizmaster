import sqlite3

conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

quizzes = [
    ("Python Basics", "Learn Python fundamentals"),
    ("Web Development", "HTML CSS JavaScript"),
    ("Database Quiz", "SQL and Database Concepts"),
    ("Computer Networks", "Networking Fundamentals")
]

cursor.executemany(
    "INSERT INTO quizzes(title, description) VALUES (?, ?)",
    quizzes
)

conn.commit()
conn.close()

print("Quiz Categories Added!")
