@echo off
cd /d "%~dp0"
if exist .venv\Scripts\python.exe (
  .venv\Scripts\python.exe backend\stop.py
) else (
  where py >nul 2>nul && (py -3 backend\stop.py) || (python backend\stop.py)
)
pause
