@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo First-time setup: creating virtual environment...
    where python.exe >nul 2>nul
    if errorlevel 1 (
        echo Error: python.exe was not found. Please install Python from https://www.python.org/ and try again.
        pause
        exit /b 1
    )

    python.exe -m venv .venv
    if errorlevel 1 (
        echo Error: failed to create the virtual environment.
        pause
        exit /b 1
    )

    echo Installing required packages...
    ".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r requirements.txt
    if errorlevel 1 (
        echo Error: failed to install required packages.
        pause
        exit /b 1
    )

    echo Setup complete.
)

echo Starting Kakeibo Tracker...
".venv\Scripts\python.exe" -m streamlit run app.py

pause
