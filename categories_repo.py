import sqlite3

from db import get_connection


def list_categories(type_: str | None = None) -> list[sqlite3.Row]:
    conn = get_connection()
    try:
        if type_:
            return conn.execute(
                "SELECT * FROM categories WHERE type = ? ORDER BY name", (type_,)
            ).fetchall()
        return conn.execute("SELECT * FROM categories ORDER BY type, name").fetchall()
    finally:
        conn.close()


def add_category(name: str, type_: str) -> None:
    conn = get_connection()
    try:
        conn.execute("INSERT INTO categories (name, type) VALUES (?, ?)", (name, type_))
        conn.commit()
    finally:
        conn.close()


def update_category(category_id: int, name: str) -> None:
    conn = get_connection()
    try:
        conn.execute("UPDATE categories SET name = ? WHERE id = ?", (name, category_id))
        conn.commit()
    finally:
        conn.close()


def delete_category(category_id: int) -> None:
    conn = get_connection()
    try:
        conn.execute("DELETE FROM categories WHERE id = ?", (category_id,))
        conn.commit()
    finally:
        conn.close()
