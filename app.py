
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
app = Flask(__name__)
app.secret_key = "quizmaster_secret_key"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('quiz.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(user[3], password):

            session['user_id'] = user[0]
            session['username'] = user[1]

            return redirect('/dashboard')

        return "Invalid Email or Password"

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        hashed_password = generate_password_hash(password)

        conn = sqlite3.connect('quiz.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )

        conn.commit()
        conn.close()

        return "Registration Successful!"

    return render_template('register.html')

@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect('quiz.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM quizzes")
    quizzes = cursor.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        username=session['username'],
        quizzes=quizzes
    )
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')
@app.route('/quiz/<int:quiz_id>', methods=['GET', 'POST'])
def quiz(quiz_id):

    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect('quiz.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        cursor.execute(
            "SELECT * FROM questions WHERE quiz_id=?",
            (quiz_id,)
        )

        questions = cursor.fetchall()

        score = 0

        for q in questions:

            selected = request.form.get(f"q{q[0]}")

            print("Selected:", selected)
            print("Correct:", q[7])

            if selected == q[7]:
                score += 1

        print("Final Score:", score)

        # Save score to database
        cursor.execute(
            "INSERT INTO scores(user_id, quiz_id, score) VALUES (?, ?, ?)",
            (session['user_id'], quiz_id, score)
        )

        conn.commit()
        conn.close()

        return redirect(f"/result/{score}")

    cursor.execute(
        "SELECT * FROM questions WHERE quiz_id=?",
        (quiz_id,)
    )

    questions = cursor.fetchall()

    conn.close()

    return render_template(
        'quiz.html',
        questions=questions
    )
@app.route('/result/<int:score>')
def result(score):

    return render_template(
        'result.html',
        score=score
    )
    
@app.route('/leaderboard')
def leaderboard():

    conn = sqlite3.connect('quiz.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT users.username,
           SUM(scores.score) as total_score,
           COUNT(scores.id) as quizzes_taken
    FROM scores
    JOIN users
    ON users.id = scores.user_id
    GROUP BY users.id
    ORDER BY total_score DESC
    """)

    leaders = cursor.fetchall()

    conn.close()

    return render_template(
        'leaderboard.html',
        leaders=leaders
    )
if __name__ == '__main__':
    app.run(debug=True)
