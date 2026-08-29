import sqlite3

from db import get_connection


def shift_year_month(year_month: str, delta_months: int) -> str:
    year, month = map(int, year_month.split("-"))
    total = year * 12 + (month - 1) + delta_months
    new_year, zero_based_month = divmod(total, 12)
    return f"{new_year:04d}-{zero_based_month + 1:02d}"


def get_budgets(year_month: str) -> list[sqlite3.Row]:
    conn = get_connection()
    try:
        return conn.execute(
            """
            SELECT b.id, b.year_month, b.category_id, b.amount, c.name AS category_name
            FROM budgets b
            JOIN categories c ON c.id = b.category_id
            WHERE b.year_month = ?
            ORDER BY c.name
            """,
            (year_month,),
        ).fetchall()
    finally:
        conn.close()


def set_budget(year_month: str, category_id: int, amount: int) -> None:
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO budgets (year_month, category_id, amount)
            VALUES (?, ?, ?)
            ON CONFLICT (year_month, category_id) DO UPDATE SET amount = excluded.amount
            """,
            (year_month, category_id, amount),
        )
        conn.commit()
    finally:
        conn.close()


def get_all_budgets() -> list[sqlite3.Row]:
    conn = get_connection()
    try:
        return conn.execute(
            """
            SELECT b.year_month, c.name AS category_name, b.amount
            FROM budgets b
            JOIN categories c ON c.id = b.category_id
            ORDER BY b.year_month, c.name
            """
        ).fetchall()
    finally:
        conn.close()


def copy_from_previous_month(year_month: str) -> int:
    prev_year_month = shift_year_month(year_month, -1)
    conn = get_connection()
    try:
        prev_budgets = conn.execute(
            "SELECT category_id, amount FROM budgets WHERE year_month = ?",
            (prev_year_month,),
        ).fetchall()
        copied = 0
        for row in prev_budgets:
            exists = conn.execute(
                "SELECT 1 FROM budgets WHERE year_month = ? AND category_id = ?",
                (year_month, row["category_id"]),
            ).fetchone()
            if exists is None:
                conn.execute(
                    "INSERT INTO budgets (year_month, category_id, amount) VALUES (?, ?, ?)",
                    (year_month, row["category_id"], row["amount"]),
                )
                copied += 1
        conn.commit()
        return copied
    finally:
        conn.close()
