import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("campus_lost_found.db")

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                status TEXT NOT NULL CHECK(status IN ('Lost','Found')),
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                location TEXT NOT NULL,
                date_reported TEXT NOT NULL,
                is_closed INTEGER NOT NULL DEFAULT 0
            )
        """)

def add_report(status, title, description, category, location, date_reported):
    with connect() as conn:
        conn.execute(
            """INSERT INTO reports(status,title,description,category,location,date_reported)
               VALUES(?,?,?,?,?,?)""",
            (status, title, description, category, location, date_reported)
        )

def get_reports():
    with connect() as conn:
        rows = conn.execute("SELECT * FROM reports ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]

def get_report_by_id(report_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM reports WHERE id=?", (report_id,)).fetchone()
        return dict(row) if row else None

def close_report(report_id):
    with connect() as conn:
        conn.execute("UPDATE reports SET is_closed=1 WHERE id=?", (report_id,))
