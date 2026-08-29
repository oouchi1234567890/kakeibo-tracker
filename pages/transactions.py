from datetime import date

import streamlit as st

from categories_repo import list_categories
from transactions_repo import (
    add_transaction,
    delete_transaction,
    get_transaction,
    list_transactions,
    update_transaction,
)

st.title("収入・支出の記録")

TYPE_LABELS = {"expense": "支出", "income": "収入"}
TYPE_LABELS_REV = {v: k for k, v in TYPE_LABELS.items()}


def amount_yen(n: int) -> str:
    return f"¥{n:,}"


st.subheader("新規登録")

col1, col2 = st.columns(2)
with col1:
    entry_date = st.date_input("日付", value=date.today(), key="new_date")
    type_label = st.radio("区分", ["支出", "収入"], horizontal=True, key="new_type")

with col2:
    type_ = TYPE_LABELS_REV[type_label]
    cats = list_categories(type_)
    if not cats:
        st.warning("カテゴリが登録されていません。先に「カテゴリ管理」から追加してください。")
        selected_cat = None
    else:
        cat_names = [c["name"] for c in cats]
        selected_name = st.selectbox("カテゴリ", cat_names, key="new_category")
        selected_cat = next(c for c in cats if c["name"] == selected_name)
    amount = st.number_input("金額（円）", min_value=1, step=1, key="new_amount")

memo = st.text_input("メモ（任意）", key="new_memo")

if st.button("登録", disabled=selected_cat is None):
    add_transaction(entry_date.isoformat(), type_, selected_cat["id"], int(amount), memo.strip())
    st.success("登録しました。")
    st.rerun()

st.divider()
st.subheader("取引一覧")

transactions = list_transactions()

st.subheader("絞り込み", divider=False)
filter_col1, filter_col2, filter_col3 = st.columns(3)
with filter_col1:
    date_from = st.date_input("開始日", value=None, key="filter_date_from")
    date_to = st.date_input("終了日", value=None, key="filter_date_to")
with filter_col2:
    all_cats = list_categories()
    cat_options = {f"{c['name']}（{TYPE_LABELS[c['type']]}）": c["id"] for c in all_cats}
    selected_cat_labels = st.multiselect("カテゴリ", list(cat_options.keys()), key="filter_categories")
with filter_col3:
    keyword = st.text_input("キーワード（メモ・カテゴリ名）", key="filter_keyword")

filtered = transactions
if date_from:
    filtered = [t for t in filtered if date.fromisoformat(t["date"]) >= date_from]
if date_to:
    filtered = [t for t in filtered if date.fromisoformat(t["date"]) <= date_to]
if selected_cat_labels:
    selected_ids = {cat_options[label] for label in selected_cat_labels}
    filtered = [t for t in filtered if t["category_id"] in selected_ids]
if keyword.strip():
    kw = keyword.strip().lower()
    filtered = [
        t
        for t in filtered
        if kw in (t["memo"] or "").lower() or kw in t["category_name"].lower()
    ]

st.caption(f"{len(transactions)}件中 {len(filtered)}件を表示")

if not transactions:
    st.info("まだ取引がありません。")
elif not filtered:
    st.info("条件に一致する取引がありません。")
else:
    table_rows = [
        {
            "日付": tx["date"],
            "区分": TYPE_LABELS[tx["type"]],
            "カテゴリ": tx["category_name"],
            "金額": amount_yen(tx["amount"]),
            "メモ": tx["memo"] or "",
        }
        for tx in filtered
    ]
    st.dataframe(table_rows, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("編集・削除")

    options = {
        tx["id"]: f"{tx['date']} {TYPE_LABELS[tx['type']]} {tx['category_name']} {amount_yen(tx['amount'])}"
        for tx in filtered
    }
    selected_id = st.selectbox(
        "編集する取引を選択",
        options=list(options.keys()),
        format_func=lambda tid: options[tid],
        key="edit_target",
    )

    tx = get_transaction(selected_id)

    edit_col1, edit_col2 = st.columns(2)
    with edit_col1:
        edit_date = st.date_input(
            "日付", value=date.fromisoformat(tx["date"]), key=f"edit_date_{selected_id}"
        )
        edit_type_label = st.radio(
            "区分",
            ["支出", "収入"],
            horizontal=True,
            index=0 if tx["type"] == "expense" else 1,
            key=f"edit_type_{selected_id}",
        )

    with edit_col2:
        edit_type = TYPE_LABELS_REV[edit_type_label]
        edit_cats = list_categories(edit_type)
        edit_cat_names = [c["name"] for c in edit_cats]
        default_index = 0
        if edit_type == tx["type"]:
            try:
                current_name = next(c["name"] for c in edit_cats if c["id"] == tx["category_id"])
                default_index = edit_cat_names.index(current_name)
            except StopIteration:
                default_index = 0
        edit_selected_name = st.selectbox(
            "カテゴリ", edit_cat_names, index=default_index, key=f"edit_category_{selected_id}"
        )
        edit_cat = next(c for c in edit_cats if c["name"] == edit_selected_name)
        edit_amount = st.number_input(
            "金額（円）", min_value=1, step=1, value=tx["amount"], key=f"edit_amount_{selected_id}"
        )

    edit_memo = st.text_input("メモ（任意）", value=tx["memo"] or "", key=f"edit_memo_{selected_id}")

    btn_col1, btn_col2 = st.columns(2)
    if btn_col1.button("更新", key=f"update_{selected_id}"):
        update_transaction(
            selected_id,
            edit_date.isoformat(),
            edit_type,
            edit_cat["id"],
            int(edit_amount),
            edit_memo.strip(),
        )
        st.success("更新しました。")
        st.rerun()
    if btn_col2.button("削除", key=f"delete_{selected_id}"):
        delete_transaction(selected_id)
        st.success("削除しました。")
        st.rerun()
