@echo off
setlocal
cd /d "%~dp0"
where docker >nul 2>nul
if errorlevel 1 (
  echo Docker was not found. Install and start Docker Desktop first.
  pause
  exit /b 1
)
docker compose up --build -d
if errorlevel 1 (
  echo Failed to start the realtime stack. Check Docker Desktop and run docker compose logs.
  pause
  exit /b 1
)
echo.
echo PricePulse realtime stack started.
echo Dashboard: http://localhost:8501
echo API docs:  http://localhost:8000/docs
echo.
echo To inspect services: docker compose ps
echo To view worker logs: docker compose logs -f worker
echo To stop: docker compose down
pause
