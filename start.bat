@echo off
cls
echo.
echo ========================================
echo Scheduler Start
echo ========================================
echo.

cd /d %~dp0

if not exist venv (
    echo Error: venv folder not found
    echo Please install virtual environment first
    pause
    exit /b 1
)

echo [1/3] Activating virtual environment...
call venv\Scripts\activate.bat

echo [2/3] Checking dependencies...
python -m pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

echo [3/3] Starting development server...
echo.
echo ========================================
echo Server started successfully!
echo ========================================
echo.
echo Open browser: http://localhost:5000
echo.
echo Username: admin
echo Password: admin123
echo.
echo Press Ctrl + C to stop
echo ========================================
echo.

python run.py

echo.
echo Server stopped
pause
