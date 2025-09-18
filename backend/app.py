from fastapi import FastAPI

app = FastAPI(title="Family Scheduler API (Hello)")

@app.get("/health")
def health():
    return {"status": "ok", "service": "family-scheduler-api"}
from backend.db import get_connection, init_db

@app.on_event("startup")
def startup_event():
    init_db()

@app.post("/members")
def add_member(name: str, role: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO family_members (name, role) VALUES (?, ?)", (name, role))
    conn.commit()
    member_id = cur.lastrowid
    conn.close()
    return {"id": member_id, "name": name, "role": role}

@app.get("/members")
def list_members():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM family_members")
    members = [dict(row) for row in cur.fetchall()]
    conn.close()
    return members

from backend.google_cal import list_upcoming_events

@app.get("/calendar/upcoming")
def upcoming_calendar_events(limit: int = 5):
    return list_upcoming_events(max_results=limit)

