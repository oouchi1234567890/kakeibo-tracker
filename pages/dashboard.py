from datetime import date

import streamlit as st

from budgets_repo import get_budgets, shift_year_month
from categories_repo import list_categories
from transactions_repo import get_expense_totals_by_category, get_monthly_totals

st.title("ダッシュボード")

today = date.today()
if "dashboard_year_month" not in st.session_state:
    st.session_state["dashboard_year_month"] = f"{today.year:04d}-{today.month:02d}"

nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
if nav_col1.button("← 前月"):
    st.session_state["dashboard_year_month"] = shift_year_month(
        st.session_state["dashboard_year_month"], -1
    )
    st.rerun()
if nav_col3.button("次月 →"):
    st.session_state["dashboard_year_month"] = shift_year_month(
        st.session_state["dashboard_year_month"], 1
    )
    st.rerun()

year_month = st.session_state["dashboard_year_month"]
nav_col2.markdown(f"### {year_month}")

st.subheader("収支サマリー")

totals = get_monthly_totals(year_month)
income = totals["income"]
expense = totals["expense"]
balance = income - expense

col1, col2, col3 = st.columns(3)
col1.metric("収入合計", f"¥{income:,}")
col2.metric("支出合計", f"¥{expense:,}")
col3.metric("収支（収入-支出）", f"¥{balance:,}")

st.divider()
st.subheader("カテゴリ別 予算対実績")

budgets = get_budgets(year_month)
actuals = get_expense_totals_by_category(year_month)
expense_categories = list_categories("expense")
budget_map = {b["category_id"]: b["amount"] for b in budgets}

target_categories = [
    cat for cat in expense_categories if budget_map.get(cat["id"], 0) > 0 or actuals.get(cat["id"], 0) > 0
]

if not target_categories:
    st.info("この月の予算・支出データがまだありません。「予算設定」「収支記録」から入力してください。")
else:
    total_budget = 0
    total_actual = 0

    for cat in target_categories:
        cat_id = cat["id"]
        budget_amount = budget_map.get(cat_id, 0)
        actual_amount = actuals.get(cat_id, 0)
        total_budget += budget_amount
        total_actual += actual_amount

        if budget_amount > 0:
            ratio = min(actual_amount / budget_amount, 1.0)
        else:
            ratio = 1.0 if actual_amount > 0 else 0.0

        st.write(f"**{cat['name']}**")
        bar_col, text_col = st.columns([3, 2])
        bar_col.progress(ratio)
        if budget_amount > 0:
            remaining = budget_amount - actual_amount
            text_col.write(f"¥{actual_amount:,} / ¥{budget_amount:,}（残り ¥{remaining:,}）")
            if actual_amount > budget_amount:
                st.warning(f"「{cat['name']}」は予算を ¥{actual_amount - budget_amount:,} 超過しています。")
        else:
            text_col.write(f"¥{actual_amount:,}（予算未設定）")

    st.divider()
    total_remaining = total_budget - total_actual
    st.metric(
        "カテゴリ予算合計に対する支出実績",
        f"¥{total_actual:,} / ¥{total_budget:,}",
        delta=f"残り ¥{total_remaining:,}" if total_budget > 0 else None,
    )
