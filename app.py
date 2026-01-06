from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("todo.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with correct schema"""
    conn = get_db()
    # Drop table if exists and recreate with correct schema
    conn.execute("DROP TABLE IF EXISTS tasks")
    conn.execute("""
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        status TEXT DEFAULT 'Pending',
        date DATE
    )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = get_db()
    # Check if table exists
    table_exists = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='tasks'"
    ).fetchone()
    
    if not table_exists:
        init_db()
        conn = get_db()  # Reconnect after initialization
    
    tasks = conn.execute("SELECT id, title, status, date FROM tasks ORDER BY date, id").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form["task"]
    date = request.form["date"]
    conn = get_db()
    conn.execute("INSERT INTO tasks (title, date, status) VALUES (?, ?, ?)",
                 (task, date, "Pending"))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/complete/<int:id>")
def complete(id):
    conn = get_db()
    conn.execute("UPDATE tasks SET status='Completed' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    # Ensure database is initialized
    init_db()
    app.run(debug=True)