import sqlite3

conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

questions = [

    # Python Quiz (quiz_id = 1)
    (1, "Which keyword is used to create a function in Python?",
     "def", "func", "function", "create", "def"),

    (1, "Which data type is used to store text?",
     "int", "float", "str", "bool", "str"),

    # Web Development Quiz (quiz_id = 2)
    (2, "What does HTML stand for?",
     "Hyper Text Markup Language",
     "Home Tool Markup Language",
     "Hyper Tool Machine Language",
     "High Text Markup Language",
     "Hyper Text Markup Language"),

    (2, "Which language is used for styling webpages?",
     "Python", "CSS", "SQL", "Java", "CSS"),

    # Database Quiz (quiz_id = 3)
    (3, "What does SQL stand for?",
     "Structured Query Language",
     "Simple Query Language",
     "Standard Query Language",
     "System Query Language",
     "Structured Query Language"),

    (3, "Which database are we using?",
     "MySQL", "MongoDB", "SQLite", "Oracle", "SQLite"),

    # Networks Quiz (quiz_id = 4)
    (4, "What does LAN stand for?",
     "Local Area Network",
     "Large Area Network",
     "Long Area Network",
     "Local Access Network",
     "Local Area Network"),

    (4, "Which protocol is used for websites?",
     "FTP", "SMTP", "HTTP", "TCP", "HTTP")
]

cursor.executemany("""
INSERT INTO questions
(quiz_id, question, option1, option2, option3, option4, answer)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", questions)

conn.commit()
conn.close()

print("Questions Added!")
