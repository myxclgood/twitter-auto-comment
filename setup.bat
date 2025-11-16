@echo off
echo ========================================
echo Twitter Auto-Comment System - Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Python is installed:
python --version
echo.

REM Create virtual environment
if exist venv (
    echo Virtual environment already exists
) else (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created successfully
)
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo.

REM Create config.json if it doesn't exist
if exist config.json (
    echo config.json already exists
) else (
    echo Creating config.json from example...
    copy config.example.json config.json
    echo config.json created successfully
    echo Please edit config.json with your Twitter credentials and settings
)
echo.

REM Create data directory
if not exist data (
    mkdir data
)

REM Create logs directory
if not exist logs (
    mkdir logs
)

echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo Next steps:
echo 1. Edit config.json with your Twitter credentials
echo 2. Place your image in the data folder
echo 3. Run the application using run.bat
echo.

deactivate
pause
