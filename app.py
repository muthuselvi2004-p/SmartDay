from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3, hashlib
from scheduler import auto_schedule
from analytics import get_stats

app = Flask(__name__)
app.secret_key = "smartday_secret"

def db():
    return sqlite3.connect("reminders.db", check_same_thread=False)

conn = db()
conn.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    user TEXT,
    task TEXT,
    time TEXT,
    completed INTEGER DEFAULT 0,
    snoozes INTEGER DEFAULT 0
)
""")
conn.commit()

def hash_pass(p):
    return hashlib.sha256(p.encode()).hexdigest()

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = hash_pass(request.form["password"])

        user = conn.execute("SELECT * FROM users WHERE username=? AND password=?", (u,p)).fetchone()
        if not user:
            conn.execute("INSERT OR IGNORE INTO users VALUES (NULL,?,?)", (u,p))
            conn.commit()
        session["user"] = u
        return redirect("/dashboard")

    return render_template("login.html")

@app.route("/dashboard", methods=["GET","POST"])
def dashboard():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        raw_tasks = request.form["tasks"].splitlines()
        schedule = auto_schedule(raw_tasks)

        for s in schedule:
            conn.execute(
                "INSERT INTO tasks (user,task,time) VALUES (?,?,?)",
                (session["user"], s["task"], s["time"])
            )
        conn.commit()

    tasks = conn.execute(
        "SELECT * FROM tasks WHERE user=?", (session["user"],)
    ).fetchall()

    stats = get_stats(session["user"])
    return render_template("dashboard.html", tasks=tasks, stats=stats)

@app.route("/complete/<int:id>")
def complete(id):
    conn.execute("UPDATE tasks SET completed=1 WHERE id=?", (id,))
    conn.commit()
    return redirect("/dashboard")

@app.route("/snooze/<int:id>")
def snooze(id):
    conn.execute("UPDATE tasks SET snoozes=snoozes+1 WHERE id=?", (id,))
    conn.commit()
    return redirect("/dashboard")

@app.route("/pending")
def pending():
    rows = conn.execute(
        "SELECT task,time FROM tasks WHERE completed=0 AND user=?",
        (session["user"],)
    ).fetchall()
    return jsonify(rows)



if __name__ == "__main__":
    app.run(debug=True)
