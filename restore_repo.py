import re
from datetime import date

import pandas as pd

from db import get_connection

TYPE_LABEL_TO_CODE = {"支出": "expense", "収入": "income"}

CATEGORIES_COLUMNS = ["カテゴリ名", "区分"]
TRANSACTIONS_COLUMNS = ["日付", "区分", "カテゴリ", "金額", "メモ"]
BUDGETS_COLUMNS = ["年月", "カテゴリ", "予算額"]


def _missing_columns_error(df: pd.DataFrame, expected: list[str], label: str) -> list[str]:
    missing = [c for c in expected if c not in df.columns]
    if missing:
        return [f"{label}: 必要な列が見つかりません（{', '.join(missing)}）"]
    return []


def validate_categories(df: pd.DataFrame) -> list[str]:
    errors = _missing_columns_error(df, CATEGORIES_COLUMNS, "カテゴリCSV")
    if errors:
        return errors

    errors = []
    seen: set[tuple[str, str]] = set()
    for i, row in df.iterrows():
        line = i + 2
        name = str(row["カテゴリ名"]).strip()
        type_label = str(row["区分"]).strip()
        if not name or name == "nan":
            errors.append(f"カテゴリCSV {line}行目: カテゴリ名が空です")
        if type_label not in TYPE_LABEL_TO_CODE:
            errors.append(f"カテゴリCSV {line}行目: 区分は「支出」か「収入」にしてください（値: {type_label}）")
            continue
        key = (name, type_label)
        if key in seen:
            errors.append(f"カテゴリCSV {line}行目: カテゴリ「{name}」（{type_label}）が重複しています")
        seen.add(key)
    return errors


def validate_transactions(df: pd.DataFrame, category_keys: set[tuple[str, str]]) -> list[str]:
    errors = _missing_columns_error(df, TRANSACTIONS_COLUMNS, "取引CSV")
    if errors:
        return errors

    errors = []
    for i, row in df.iterrows():
        line = i + 2
        date_str = str(row["日付"]).strip()
        try:
            date.fromisoformat(date_str)
        except ValueError:
            errors.append(f"取引CSV {line}行目: 日付の形式が不正です（値: {date_str}）")

        type_label = str(row["区分"]).strip()
        if type_label not in TYPE_LABEL_TO_CODE:
            errors.append(f"取引CSV {line}行目: 区分は「支出」か「収入」にしてください（値: {type_label}）")
            continue

        cat_name = str(row["カテゴリ"]).strip()
        if (cat_name, type_label) not in category_keys:
            errors.append(f"取引CSV {line}行目: カテゴリ「{cat_name}」（{type_label}）がカテゴリCSVに存在しません")

        amount = str(row["金額"]).strip()
        try:
            if int(amount) <= 0:
                raise ValueError
        except ValueError:
            errors.append(f"取引CSV {line}行目: 金額は1以上の整数にしてください（値: {amount}）")
    return errors


def validate_budgets(df: pd.DataFrame, expense_category_names: set[str]) -> list[str]:
    errors = _missing_columns_error(df, BUDGETS_COLUMNS, "予算CSV")
    if errors:
        return errors

    errors = []
    for i, row in df.iterrows():
        line = i + 2
        ym = str(row["年月"]).strip()
        if not re.fullmatch(r"\d{4}-\d{2}", ym):
            errors.append(f"予算CSV {line}行目: 年月はYYYY-MM形式にしてください（値: {ym}）")

        cat_name = str(row["カテゴリ"]).strip()
        if cat_name not in expense_category_names:
            errors.append(f"予算CSV {line}行目: カテゴリ「{cat_name}」は支出カテゴリCSVに存在しません")

        amount = str(row["予算額"]).strip()
        try:
            if int(amount) < 0:
                raise ValueError
        except ValueError:
            errors.append(f"予算CSV {line}行目: 予算額は0以上の整数にしてください（値: {amount}）")
    return errors


def restore_all(
    categories_df: pd.DataFrame,
    transactions_df: pd.DataFrame | None,
    budgets_df: pd.DataFrame | None,
) -> dict[str, int]:
    conn = get_connection()
    try:
        conn.execute("DELETE FROM transactions")
        conn.execute("DELETE FROM budgets")
        conn.execute("DELETE FROM categories")

        category_id_map: dict[tuple[str, str], int] = {}
        for _, row in categories_df.iterrows():
            name = str(row["カテゴリ名"]).strip()
            type_ = TYPE_LABEL_TO_CODE[str(row["区分"]).strip()]
            cur = conn.execute(
                "INSERT INTO categories (name, type) VALUES (?, ?)", (name, type_)
            )
            category_id_map[(name, type_)] = cur.lastrowid

        tx_count = 0
        if transactions_df is not None:
            for _, row in transactions_df.iterrows():
                type_ = TYPE_LABEL_TO_CODE[str(row["区分"]).strip()]
                name = str(row["カテゴリ"]).strip()
                category_id = category_id_map[(name, type_)]
                memo = row["メモ"]
                memo = "" if pd.isna(memo) else str(memo)
                conn.execute(
                    """
                    INSERT INTO transactions (date, type, category_id, amount, memo)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (str(row["日付"]).strip(), type_, category_id, int(str(row["金額"]).strip()), memo),
                )
                tx_count += 1

        budget_count = 0
        if budgets_df is not None:
            for _, row in budgets_df.iterrows():
                name = str(row["カテゴリ"]).strip()
                category_id = category_id_map[(name, "expense")]
                conn.execute(
                    """
                    INSERT INTO budgets (year_month, category_id, amount)
                    VALUES (?, ?, ?)
                    """,
                    (str(row["年月"]).strip(), category_id, int(str(row["予算額"]).strip())),
                )
                budget_count += 1

        conn.commit()
        return {
            "categories": len(categories_df),
            "transactions": tx_count,
            "budgets": budget_count,
        }
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
