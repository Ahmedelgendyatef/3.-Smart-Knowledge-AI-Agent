@echo off
cd /d "%~dp0"

start "Smart Knowledge Backend" cmd /k "uv run uvicorn app.main:app --reload --reload-dir app"

timeout /t 3 /nobreak >nul

start "Smart Knowledge Frontend" cmd /k "uv run streamlit run frontend/app.py"