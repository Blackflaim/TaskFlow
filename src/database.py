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