import sqlite3

from db import get_connection


def list_transactions() -> list[sqlite3.Row]:
    conn = get_connection()
    try:
        return conn.execute(
            """
            SELECT t.id, t.date, t.type, t.category_id, t.amount, t.memo, c.name AS category_name
            FROM transactions t
            JOIN categories c ON c.id = t.category_id
            ORDER BY t.date DESC, t.id DESC
            """
        ).fetchall()
    finally:
        conn.close()


def get_transaction(transaction_id: int) -> sqlite3.Row | None:
    conn = get_connection()
    try:
        return conn.execute(
            "SELECT * FROM transactions WHERE id = ?", (transaction_id,)
        ).fetchone()
    finally:
        conn.close()


def add_transaction(date: str, type_: str, category_id: int, amount: int, memo: str) -> None:
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO transactions (date, type, category_id, amount, memo)
            VALUES (?, ?, ?, ?, ?)
            """,
            (date, type_, category_id, amount, memo),
        )
        conn.commit()
    finally:
        conn.close()


def update_transaction(
    transaction_id: int, date: str, type_: str, category_id: int, amount: int, memo: str
) -> None:
    conn = get_connection()
    try:
        conn.execute(
            """
            UPDATE transactions
            SET date = ?, type = ?, category_id = ?, amount = ?, memo = ?
            WHERE id = ?
            """,
            (date, type_, category_id, amount, memo, transaction_id),
        )
        conn.commit()
    finally:
        conn.close()


def delete_transaction(transaction_id: int) -> None:
    conn = get_connection()
    try:
        conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
        conn.commit()
    finally:
        conn.close()


def get_expense_totals_by_category(year_month: str) -> dict[int, int]:
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT category_id, SUM(amount) AS total
            FROM transactions
            WHERE type = 'expense' AND substr(date, 1, 7) = ?
            GROUP BY category_id
            """,
            (year_month,),
        ).fetchall()
        return {row["category_id"]: row["total"] for row in rows}
    finally:
        conn.close()


def get_monthly_totals(year_month: str) -> dict[str, int]:
    conn = get_connection()
    try:
        row = conn.execute(
            """
            SELECT
                COALESCE(SUM(CASE WHEN type = 'income' THEN amount ELSE 0 END), 0) AS income,
                COALESCE(SUM(CASE WHEN type = 'expense' THEN amount ELSE 0 END), 0) AS expense
            FROM transactions
            WHERE substr(date, 1, 7) = ?
            """,
            (year_month,),
        ).fetchone()
        return {"income": row["income"], "expense": row["expense"]}
    finally:
        conn.close()


def get_monthly_totals_series(year_months: list[str]) -> dict[str, dict[str, int]]:
    result = {ym: {"income": 0, "expense": 0} for ym in year_months}
    if not year_months:
        return result

    conn = get_connection()
    try:
        placeholders = ",".join("?" for _ in year_months)
        rows = conn.execute(
            f"""
            SELECT
                substr(date, 1, 7) AS ym,
                COALESCE(SUM(CASE WHEN type = 'income' THEN amount ELSE 0 END), 0) AS income,
                COALESCE(SUM(CASE WHEN type = 'expense' THEN amount ELSE 0 END), 0) AS expense
            FROM transactions
            WHERE substr(date, 1, 7) IN ({placeholders})
            GROUP BY ym
            """,
            year_months,
        ).fetchall()
        for row in rows:
            result[row["ym"]] = {"income": row["income"], "expense": row["expense"]}
        return result
    finally:
        conn.close()
