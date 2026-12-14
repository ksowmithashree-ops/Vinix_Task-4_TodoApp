"""To-Do List Web App - Flask + SQLite
Run:  pip install -r requirements.txt
      python app.py
Open: http://127.0.0.1:5000
"""
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, g

app = Flask(__name__)
DATABASE = "todo.db"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DATABASE) as db:
        db.execute(
            """CREATE TABLE IF NOT EXISTS tasks (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   title TEXT NOT NULL,
                   done INTEGER NOT NULL DEFAULT 0,
                   created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
               )"""
        )


@app.route("/")
def index():
    flt = request.args.get("filter", "all")
    query = "SELECT * FROM tasks"
    if flt == "active":
        query += " WHERE done = 0"
    elif flt == "completed":
        query += " WHERE done = 1"
    tasks = get_db().execute(query + " ORDER BY id DESC").fetchall()
    counts = get_db().execute(
        "SELECT COUNT(*) AS total, COALESCE(SUM(done),0) AS done FROM tasks"
    ).fetchone()
    return render_template("index.html", tasks=tasks, flt=flt, counts=counts)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        db = get_db()
        db.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        db.commit()
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    db = get_db()
    db.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    db.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/edit/<int:task_id>", methods=["POST"])
def edit(task_id):
    title = request.form.get("title", "").strip()
    if title:
        db = get_db()
        db.execute("UPDATE tasks SET title = ? WHERE id = ?", (title, task_id))
        db.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/clear", methods=["POST"])
def clear():
    db = get_db()
    db.execute("DELETE FROM tasks WHERE done = 1")
    db.commit()
    return redirect(url_for("index"))


init_db()

if __name__ == "__main__":
    app.run(debug=True)
