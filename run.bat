@echo off
echo ========================================
echo Twitter Auto-Comment System
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if config.json exists
if not exist config.json (
    echo Error: config.json not found
    echo Please copy config.example.json to config.json and fill in your settings
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

REM Run the application
echo.
echo Starting Twitter Auto-Comment System...
echo Press Ctrl+C to stop
echo.
python main.py

REM Deactivate virtual environment
deactivate

pause
