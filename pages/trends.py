from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st

from budgets_repo import shift_year_month
from categories_repo import list_categories
from transactions_repo import get_expense_totals_by_category, get_monthly_totals_series

st.title("支出傾向グラフ・過去比較")

MONTHS_TO_SHOW = 12
AVG_WINDOW = 3

today = date.today()
if "trends_year_month" not in st.session_state:
    st.session_state["trends_year_month"] = f"{today.year:04d}-{today.month:02d}"

nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
if nav_col1.button("← 前月"):
    st.session_state["trends_year_month"] = shift_year_month(
        st.session_state["trends_year_month"], -1
    )
    st.rerun()
if nav_col3.button("次月 →"):
    st.session_state["trends_year_month"] = shift_year_month(
        st.session_state["trends_year_month"], 1
    )
    st.rerun()

year_month = st.session_state["trends_year_month"]
nav_col2.markdown(f"### 基準月: {year_month}")

months = []
ym = year_month
for _ in range(MONTHS_TO_SHOW):
    months.append(ym)
    ym = shift_year_month(ym, -1)
months.reverse()

series = get_monthly_totals_series(months)

st.subheader(f"月次推移（過去{MONTHS_TO_SHOW}か月）")

trend_df = pd.DataFrame(
    [{"年月": m, "支出": series[m]["expense"], "収入": series[m]["income"]} for m in months]
)
trend_df_melt = trend_df.melt(id_vars="年月", value_vars=["支出", "収入"], var_name="区分", value_name="金額")
fig_trend = px.bar(trend_df_melt, x="年月", y="金額", color="区分", barmode="group")
st.plotly_chart(fig_trend, use_container_width=True)

st.divider()
st.subheader(f"{year_month} のカテゴリ別支出内訳")

actuals = get_expense_totals_by_category(year_month)
expense_categories = list_categories("expense")
pie_rows = [
    {"カテゴリ": cat["name"], "金額": actuals.get(cat["id"], 0)}
    for cat in expense_categories
    if actuals.get(cat["id"], 0) > 0
]

if not pie_rows:
    st.info(f"{year_month} の支出データがありません。")
else:
    pie_df = pd.DataFrame(pie_rows)
    fig_pie = px.pie(pie_df, names="カテゴリ", values="金額")
    st.plotly_chart(fig_pie, use_container_width=True)

st.divider()
st.subheader("過去との比較")

this_month_expense = series[year_month]["expense"]
last_month = shift_year_month(year_month, -1)
last_month_expense = series.get(last_month, {"expense": 0})["expense"]

past_months = [m for m in months if m != year_month][-AVG_WINDOW:]
avg_expense = (
    sum(series[m]["expense"] for m in past_months) / len(past_months) if past_months else 0
)

diff_last = this_month_expense - last_month_expense
diff_avg = this_month_expense - avg_expense

compare_col1, compare_col2 = st.columns(2)
compare_col1.metric(
    f"先月（{last_month}）比",
    f"¥{this_month_expense:,}",
    delta=f"¥{diff_last:,}",
    delta_color="inverse",
)
compare_col2.metric(
    f"過去{AVG_WINDOW}か月平均比",
    f"¥{this_month_expense:,}",
    delta=f"¥{diff_avg:,.0f}" if past_months else "データなし",
    delta_color="inverse",
)

if diff_last > 0:
    st.warning(f"先月より支出が ¥{diff_last:,} 多くなっています。")
if past_months and diff_avg > 0:
    st.warning(f"過去{AVG_WINDOW}か月平均より支出が ¥{diff_avg:,.0f} 多くなっています。")
