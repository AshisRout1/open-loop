"""Local follow-up tracker and weekly review digest."""
from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Iterable
from uuid import uuid4


DEFAULT_DB = Path.home() / ".open-loop" / "open_loop.sqlite3"


@dataclass(frozen=True)
class FollowUp:
    id: str
    promise: str
    person: str
    due_date: date | None
    status: str
    created_at: datetime
    updated_at: datetime
    notes: str = ""


def connect(db_path: Path = DEFAULT_DB) -> sqlite3.Connection:
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("""CREATE TABLE IF NOT EXISTS follow_ups (
        id TEXT PRIMARY KEY, promise TEXT NOT NULL, person TEXT NOT NULL,
        due_date TEXT, status TEXT NOT NULL CHECK(status IN ('open','done')),
        created_at TEXT NOT NULL, updated_at TEXT NOT NULL, notes TEXT NOT NULL DEFAULT ''
    )""")
    return conn


@contextmanager
def _session(db_path: Path):
    conn = connect(db_path)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def _record(row: sqlite3.Row) -> FollowUp:
    return FollowUp(row["id"], row["promise"], row["person"],
                    date.fromisoformat(row["due_date"]) if row["due_date"] else None,
                    row["status"], datetime.fromisoformat(row["created_at"]),
                    datetime.fromisoformat(row["updated_at"]), row["notes"])


def add_follow_up(promise: str, person: str, due_date: date | None = None,
                  notes: str = "", db_path: Path = DEFAULT_DB,
                  today: date | None = None) -> FollowUp:
    promise, person, notes = promise.strip(), person.strip(), notes.strip()
    if not promise:
        raise ValueError("Promise cannot be empty")
    if not person:
        raise ValueError("Person cannot be empty")
    if due_date and due_date < (today or date.today()):
        raise ValueError("Due date cannot be in the past")
    now = datetime.now().replace(microsecond=0)
    item_id = uuid4().hex[:12]
    with _session(db_path) as conn:
        conn.execute("INSERT INTO follow_ups VALUES (?, ?, ?, ?, 'open', ?, ?, ?)",
                     (item_id, promise, person, due_date.isoformat() if due_date else None,
                      now.isoformat(), now.isoformat(), notes))
        row = conn.execute("SELECT * FROM follow_ups WHERE id = ?", (item_id,)).fetchone()
    return _record(row)


def list_follow_ups(db_path: Path = DEFAULT_DB, include_done: bool = False) -> list[FollowUp]:
    with _session(db_path) as conn:
        query = "SELECT * FROM follow_ups"
        if not include_done:
            query += " WHERE status = 'open'"
        query += " ORDER BY CASE WHEN due_date IS NULL THEN 1 ELSE 0 END, due_date, created_at"
        return [_record(row) for row in conn.execute(query)]


def complete_follow_up(item_id: str, db_path: Path = DEFAULT_DB) -> bool:
    with _session(db_path) as conn:
        cur = conn.execute("UPDATE follow_ups SET status='done', updated_at=? WHERE id=? AND status='open'",
                           (datetime.now().replace(microsecond=0).isoformat(), item_id))
        return cur.rowcount == 1


def due_state(item: FollowUp, today: date | None = None) -> str:
    today = today or date.today()
    if item.status == "done":
        return "Done"
    if item.due_date is None:
        return "No date"
    if item.due_date < today:
        return f"Overdue by {(today - item.due_date).days}d"
    if item.due_date == today:
        return "Due today"
    if item.due_date <= today + timedelta(days=7):
        return "Due this week"
    return "On track"


def weekly_digest(items: Iterable[FollowUp], today: date | None = None,
                  stale_after_days: int = 7) -> str:
    today = today or date.today()
    open_items = [item for item in items if item.status == "open"]
    overdue = [item for item in open_items if item.due_date and item.due_date < today]
    upcoming = [item for item in open_items if item.due_date and today <= item.due_date <= today + timedelta(days=7)]
    stale = [item for item in open_items if (today - item.updated_at.date()).days >= stale_after_days]

    def section(title: str, selected: list[FollowUp]) -> list[str]:
        lines = [f"## {title}"]
        if not selected:
            lines.append("- Nothing here.")
        for item in selected:
            due = f" — due {item.due_date.isoformat()}" if item.due_date else ""
            lines.append(f"- **{item.promise}** — {item.person}{due} (`{item.id}`)")
        return lines

    lines = [f"# Open Loop weekly review — {today.isoformat()}",
             f"\n{len(open_items)} open follow-up(s): {len(overdue)} overdue, {len(upcoming)} due in the next 7 days, {len(stale)} untouched for {stale_after_days}+ days.\n"]
    lines += section("Overdue", overdue) + [""] + section("Due in the next 7 days", upcoming) + [""] + section("Needs a nudge", stale)
    return "\n".join(lines) + "\n"
