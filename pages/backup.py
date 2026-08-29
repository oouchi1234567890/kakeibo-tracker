from datetime import date

import pandas as pd
import streamlit as st

from budgets_repo import get_all_budgets
from categories_repo import list_categories
from db import DB_PATH
from restore_repo import restore_all, validate_budgets, validate_categories, validate_transactions
from transactions_repo import list_transactions

st.title("データバックアップ")

TYPE_LABELS = {"expense": "支出", "income": "収入"}


def to_csv_bytes(df: pd.DataFrame) -> bytes:
    return df.to_csv(index=False).encode("utf-8-sig")


st.subheader("SQLiteファイルのバックアップ")
st.write(
    "カテゴリ・取引・予算のすべてのデータは、以下の1つのファイルに保存されています。"
    "このファイルをコピーしておけば、それだけで完全なバックアップになります。"
)
st.code(str(DB_PATH))
st.write(
    "**手順:** アプリを停止した状態（`Ctrl+C`）で、上記ファイルをUSBメモリやクラウドストレージなど"
    "別の場所にコピーしてください。復元したいときは、コピーしたファイルを同じ場所に戻すだけです。"
)

st.divider()
st.subheader("CSVエクスポート")
st.write("特定のデータだけをExcel等で確認・活用したい場合は、以下からCSVをダウンロードできます。")

today_str = date.today().isoformat()

transactions = list_transactions()
tx_df = pd.DataFrame(
    [
        {
            "日付": t["date"],
            "区分": TYPE_LABELS[t["type"]],
            "カテゴリ": t["category_name"],
            "金額": t["amount"],
            "メモ": t["memo"] or "",
        }
        for t in transactions
    ],
    columns=["日付", "区分", "カテゴリ", "金額", "メモ"],
)
st.write(f"取引データ: {len(tx_df)}件")
st.download_button(
    "取引データをCSVダウンロード",
    data=to_csv_bytes(tx_df),
    file_name=f"transactions_{today_str}.csv",
    mime="text/csv",
)

categories = list_categories()
cat_df = pd.DataFrame(
    [{"カテゴリ名": c["name"], "区分": TYPE_LABELS[c["type"]]} for c in categories],
    columns=["カテゴリ名", "区分"],
)
st.write(f"カテゴリデータ: {len(cat_df)}件")
st.download_button(
    "カテゴリデータをCSVダウンロード",
    data=to_csv_bytes(cat_df),
    file_name=f"categories_{today_str}.csv",
    mime="text/csv",
)

budgets = get_all_budgets()
budget_df = pd.DataFrame(
    [{"年月": b["year_month"], "カテゴリ": b["category_name"], "予算額": b["amount"]} for b in budgets],
    columns=["年月", "カテゴリ", "予算額"],
)
st.write(f"予算データ: {len(budget_df)}件")
st.download_button(
    "予算データをCSVダウンロード",
    data=to_csv_bytes(budget_df),
    file_name=f"budgets_{today_str}.csv",
    mime="text/csv",
)

st.divider()
st.subheader("CSVからの復元（リストア）")
st.warning(
    "この操作を実行すると、現在のカテゴリ・取引・予算のデータはすべて削除され、"
    "アップロードしたCSVの内容に置き換わります。取り消せない操作のため、実行前に"
    "上記のSQLiteファイルをバックアップしておくことを強くおすすめします。"
)
st.write(
    "上記でダウンロードしたのと同じ形式のCSVをアップロードしてください。"
    "カテゴリCSVは必須です（取引・予算のカテゴリの照合に使うため）。"
    "取引・予算CSVを指定しない場合、そのデータは空になります。"
)

restore_cat_file = st.file_uploader("カテゴリCSV（必須）", type="csv", key="restore_categories")
restore_tx_file = st.file_uploader("取引CSV（任意）", type="csv", key="restore_transactions")
restore_budget_file = st.file_uploader("予算CSV（任意）", type="csv", key="restore_budgets")

restore_confirmed = st.checkbox("既存データがすべて削除されることを理解し、復元を実行することに同意します")

if st.button("検証して復元を実行", disabled=restore_cat_file is None or not restore_confirmed):
    try:
        categories_df = pd.read_csv(restore_cat_file, dtype=str, encoding="utf-8-sig")
        transactions_df = (
            pd.read_csv(restore_tx_file, dtype=str, encoding="utf-8-sig")
            if restore_tx_file is not None
            else None
        )
        restore_budgets_df = (
            pd.read_csv(restore_budget_file, dtype=str, encoding="utf-8-sig")
            if restore_budget_file is not None
            else None
        )
    except Exception as e:
        st.error(f"CSVの読み込みに失敗しました: {e}")
    else:
        errors = validate_categories(categories_df)
        if not errors:
            category_keys = {
                (str(r["カテゴリ名"]).strip(), str(r["区分"]).strip())
                for _, r in categories_df.iterrows()
            }
            expense_names = {name for name, label in category_keys if label == "支出"}
            if transactions_df is not None:
                errors += validate_transactions(transactions_df, category_keys)
            if restore_budgets_df is not None:
                errors += validate_budgets(restore_budgets_df, expense_names)

        if errors:
            st.error("以下のエラーが見つかったため、復元を中止しました。CSVを修正して再度アップロードしてください。")
            for e in errors[:50]:
                st.write(f"- {e}")
            if len(errors) > 50:
                st.write(f"...ほか {len(errors) - 50} 件のエラー")
        else:
            summary = restore_all(categories_df, transactions_df, restore_budgets_df)
            st.success(
                f"復元が完了しました（カテゴリ {summary['categories']}件 / "
                f"取引 {summary['transactions']}件 / 予算 {summary['budgets']}件）。"
            )
            st.info("画面左上のメニューから他のページを開き直すと、最新のデータが反映されます。")
