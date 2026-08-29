import streamlit as st

from db import init_db

st.set_page_config(page_title="家計簿アプリ", page_icon="💰")

init_db()

pages = [
    st.Page("pages/home.py", title="ホーム", icon="🏠"),
    st.Page("pages/categories.py", title="カテゴリ管理", icon="🏷️"),
    st.Page("pages/transactions.py", title="収支記録", icon="💴"),
    st.Page("pages/budget.py", title="予算設定", icon="🎯"),
    st.Page("pages/dashboard.py", title="ダッシュボード", icon="📊"),
    st.Page("pages/trends.py", title="傾向グラフ", icon="📈"),
    st.Page("pages/backup.py", title="バックアップ", icon="💾"),
]

st.navigation(pages).run()
