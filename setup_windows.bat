@echo off
setlocal
cd /d "%~dp0"
echo ========================================
echo   PricePulse - Windows Setup
echo ========================================
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 (echo Failed to create virtual environment. & pause & exit /b 1)
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env copy .env.example .env
if not exist "data\generated\sales_training.csv" python scripts\generate_data.py
if not exist "ml_models\saved_models\metadata.json" python scripts\train_models.py
echo.
echo Setup complete. Existing database and generated dataset were preserved.
echo Run run_windows.bat to start the API and dashboard.
pause
