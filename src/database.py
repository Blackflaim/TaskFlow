"""SQLite database module for TaskFlow."""

import sqlite3
from pathlib import Path

DB_PATH = Path("taskflow.db")


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    return sqlite3.connect(db_path)


def init_db(db_path: Path = DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT DEFAULT 'General',
                priority TEXT DEFAULT 'Medium',
                deadline TEXT,
                status TEXT DEFAULT 'In Progress'
            )
            """
        )
        conn.commit()

def add_task(
    title: str,
    category: str = "General",
    priority: str = "Medium",
    deadline: str | None = None,
    db_path: Path = DB_PATH,
) -> int:
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO tasks (title, category, priority, deadline)
            VALUES (?, ?, ?, ?)
            """,
            (title, category, priority, deadline),
        )
        conn.commit()
        return int(cursor.lastrowid)


def get_all_tasks(db_path: Path = DB_PATH) -> list[tuple]:
    with get_connection(db_path) as conn:
        cursor = conn.execute("SELECT * FROM tasks ORDER BY id DESC")
        return cursor.fetchall()

def update_task_status(
    task_id: int, status: str, db_path: Path = DB_PATH
) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            "UPDATE tasks SET status = ? WHERE id = ?",
            (status, task_id),
        )
        conn.commit()


def delete_task(task_id: int, db_path: Path = DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()