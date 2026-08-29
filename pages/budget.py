from datetime import date

import streamlit as st

from budgets_repo import copy_from_previous_month, get_budgets, set_budget, shift_year_month
from categories_repo import list_categories

st.title("月次予算設定")

today = date.today()
if "budget_year_month" not in st.session_state:
    st.session_state["budget_year_month"] = f"{today.year:04d}-{today.month:02d}"

nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
if nav_col1.button("← 前月"):
    st.session_state["budget_year_month"] = shift_year_month(
        st.session_state["budget_year_month"], -1
    )
    st.rerun()
if nav_col3.button("次月 →"):
    st.session_state["budget_year_month"] = shift_year_month(
        st.session_state["budget_year_month"], 1
    )
    st.rerun()

year_month = st.session_state["budget_year_month"]
nav_col2.markdown(f"### {year_month}")

expense_categories = list_categories("expense")

if not expense_categories:
    st.warning("支出カテゴリが登録されていません。先に「カテゴリ管理」から追加してください。")
    st.stop()

existing = {b["category_id"]: b["amount"] for b in get_budgets(year_month)}

if st.button("前月の予算をコピー"):
    copied = copy_from_previous_month(year_month)
    if copied:
        st.success(f"{copied}件のカテゴリの予算をコピーしました。")
    else:
        st.info("コピーできる前月の予算がありませんでした（前月未設定、または既に今月に設定済みです）。")
    st.rerun()

st.divider()
st.subheader("カテゴリ別予算")

with st.form("budget_form"):
    inputs = {}
    for cat in expense_categories:
        inputs[cat["id"]] = st.number_input(
            cat["name"],
            min_value=0,
            step=1000,
            value=existing.get(cat["id"], 0),
            key=f"budget_{year_month}_{cat['id']}",
        )
    submitted = st.form_submit_button("保存")
    if submitted:
        for cat_id, amount in inputs.items():
            set_budget(year_month, cat_id, int(amount))
        st.success("予算を保存しました。")
        st.rerun()

st.metric(f"{year_month} のカテゴリ予算合計", f"¥{sum(inputs.values()):,}")
