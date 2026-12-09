@echo off
cd /d "%~dp0"
where py >nul 2>nul && (set "PY=py -3") || (set "PY=python")
%PY% --version || (echo Install Python 3.10+ from python.org. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe %PY% -m venv .venv
if not exist .venv\Scripts\python.exe (echo Could not create virtual environment. & pause & exit /b 1)
echo Installing optional dependencies. Internet is required only for installation.
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 echo Some dependencies were not installed. Browser simulation still works.
.venv\Scripts\python.exe backend\server.py --check
pause
