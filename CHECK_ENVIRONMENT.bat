@echo off
cd /d "%~dp0"
if exist LOCAL_ENV.bat call LOCAL_ENV.bat
if exist .venv\Scripts\python.exe (
  .venv\Scripts\python.exe backend\server.py --check
) else (
  where py >nul 2>nul && (py -3 backend\server.py --check) || (python backend\server.py --check)
)
pause
