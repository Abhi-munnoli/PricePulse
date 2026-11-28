@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Virtual environment not found. Run setup_windows.bat first.
  pause
  exit /b 1
)
start "PricePulse API" cmd /k "cd /d ""%~dp0"" && .venv\Scripts\python.exe -m uvicorn backend.app.main:app --reload"
timeout /t 3 /nobreak >nul
start "PricePulse Frontend" cmd /k "cd /d ""%~dp0"" && .venv\Scripts\python.exe -m streamlit run frontend\app.py"
