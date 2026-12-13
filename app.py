from flask import Flask, jsonify, render_template, request
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).resolve().parent / "team.db"
SAMPLE_MEMBERS = [
    ("Aarav Sharma", "Frontend Developer", 1),
    ("Diya Patel", "Backend Developer", 1),
    ("Kabir Singh", "UI/UX Designer", 0),
    ("Meera Nair", "QA Engineer", 1),
    ("Ishaan Gupta", "DevOps Engineer", 0),
    ("Ananya Rao", "Project Manager", 1),
    ("Rohan Das", "Data Analyst", 0),
]

def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0 CHECK(available IN (0,1))
        )""")
        if db.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
            db.executemany("INSERT INTO members(name, role, available) VALUES(?,?,?)", SAMPLE_MEMBERS)

def serialize(row):
    return {"id": row["id"], "name": row["name"], "role": row["role"], "available": bool(row["available"])}

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/members")
def members():
    with get_db() as db:
        rows = db.execute("SELECT id,name,role,available FROM members ORDER BY id").fetchall()
    data = [serialize(row) for row in rows]
    return jsonify(members=data, available_count=sum(m["available"] for m in data))

@app.patch("/members/<int:member_id>")
def update_member(member_id):
    payload = request.get_json(silent=True) or {}
    if not isinstance(payload.get("available"), bool):
        return jsonify(error="Send available as true or false."), 400
    with get_db() as db:
        result = db.execute("UPDATE members SET available=? WHERE id=?", (int(payload["available"]), member_id))
        if result.rowcount == 0:
            return jsonify(error="Member not found."), 404
        row = db.execute("SELECT id,name,role,available FROM members WHERE id=?", (member_id,)).fetchone()
    return jsonify(member=serialize(row))

@app.get("/health")
def health():
    return jsonify(status="ok")

init_db()
if __name__ == "__main__":
    app.run(debug=True)
