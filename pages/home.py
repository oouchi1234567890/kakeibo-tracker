import streamlit as st

from db import DB_PATH

st.title("家計簿アプリ")
st.success(f"DB接続OK: {DB_PATH}")
st.write("これから収支の記録・予算管理・支出傾向の確認などの機能を追加していきます。")
