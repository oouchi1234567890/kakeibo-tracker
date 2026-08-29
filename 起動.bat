@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo 家計簿アプリを起動します...
".venv\Scripts\python.exe" -m streamlit run app.py

pause
