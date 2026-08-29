import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "kakeibo.db"

DEFAULT_CATEGORIES = [
    ("食費", "expense"),
    ("住居費", "expense"),
    ("水道光熱費", "expense"),
    ("通信費", "expense"),
    ("交通費", "expense"),
    ("日用品", "expense"),
    ("医療費", "expense"),
    ("娯楽費", "expense"),
    ("被服費", "expense"),
    ("交際費", "expense"),
    ("教育費", "expense"),
    ("その他", "expense"),
    ("給与", "income"),
    ("副収入", "income"),
    ("賞与", "income"),
    ("その他", "income"),
]


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (name, type)
            )
            """
        )
        count = conn.execute("SELECT COUNT(*) FROM categories").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO categories (name, type) VALUES (?, ?)",
                DEFAULT_CATEGORIES,
            )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
                category_id INTEGER NOT NULL REFERENCES categories(id),
                amount INTEGER NOT NULL CHECK (amount > 0),
                memo TEXT,
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                year_month TEXT NOT NULL,
                category_id INTEGER NOT NULL REFERENCES categories(id),
                amount INTEGER NOT NULL CHECK (amount >= 0),
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (year_month, category_id)
            )
            """
        )
        conn.commit()
    finally:
        conn.close()
