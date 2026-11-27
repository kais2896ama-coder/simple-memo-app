from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("memos.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        if content:
            with get_db() as conn:
                conn.execute("INSERT INTO memos (content) VALUES (?)", (content,))
        return redirect(url_for("index"))

    with get_db() as conn:
        memos = conn.execute(
            "SELECT id, content, created_at FROM memos ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", memos=memos)

@app.route("/delete/<int:memo_id>", methods=["POST"])
def delete(memo_id):
    with get_db() as conn:
        conn.execute("DELETE FROM memos WHERE id = ?", (memo_id,))
    return redirect(url_for("index"))

init_db()

if __name__ == "__main__":
    app.run(debug=True)
