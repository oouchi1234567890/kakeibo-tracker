@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo Starting Kakeibo Tracker...
".venv\Scripts\python.exe" -m streamlit run app.py

pause
