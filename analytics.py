import sqlite3

def get_stats(user):
    db = sqlite3.connect("reminders.db")
    total = db.execute("SELECT COUNT(*) FROM tasks WHERE user=?", (user,)).fetchone()[0]
    done = db.execute("SELECT COUNT(*) FROM tasks WHERE completed=1 AND user=?", (user,)).fetchone()[0]

    return {
        "total": total,
        "done": done,
        "rate": int((done/total)*100) if total else 0
    }
