import sqlite3

import streamlit as st

from categories_repo import add_category, delete_category, list_categories, update_category

st.title("カテゴリ管理")


def render_category_list(type_: str) -> None:
    categories = list_categories(type_)
    if not categories:
        st.info("カテゴリがまだありません。")
        return

    for cat in categories:
        col1, col2, col3 = st.columns([4, 1, 1])
        new_name = col1.text_input(
            "名称",
            value=cat["name"],
            key=f"name_{type_}_{cat['id']}",
            label_visibility="collapsed",
        )
        if col2.button("保存", key=f"save_{type_}_{cat['id']}"):
            new_name = new_name.strip()
            if not new_name:
                st.error("カテゴリ名を入力してください。")
            else:
                try:
                    update_category(cat["id"], new_name)
                    st.success(f"「{new_name}」に更新しました。")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("同じ名前のカテゴリが既に存在します。")
        if col3.button("削除", key=f"delete_{type_}_{cat['id']}"):
            try:
                delete_category(cat["id"])
                st.success(f"「{cat['name']}」を削除しました。")
                st.rerun()
            except sqlite3.IntegrityError:
                st.error("このカテゴリは取引で使用されているため削除できません。")


def render_add_form(type_: str) -> None:
    with st.form(key=f"add_form_{type_}", clear_on_submit=True):
        name = st.text_input("新しいカテゴリ名")
        submitted = st.form_submit_button("追加")
        if submitted:
            name = name.strip()
            if not name:
                st.error("カテゴリ名を入力してください。")
            else:
                try:
                    add_category(name, type_)
                    st.success(f"「{name}」を追加しました。")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("同じ名前のカテゴリが既に存在します。")


tab_expense, tab_income = st.tabs(["支出カテゴリ", "収入カテゴリ"])

with tab_expense:
    render_category_list("expense")
    st.divider()
    render_add_form("expense")

with tab_income:
    render_category_list("income")
    st.divider()
    render_add_form("income")
