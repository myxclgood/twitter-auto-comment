@echo off
echo ========================================
echo Building Executable for Windows
echo ========================================
echo.

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
)

REM Clean previous builds
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Build the executable
echo Building executable...
pyinstaller --noconfirm ^
    --onefile ^
    --console ^
    --name TwitterAutoComment ^
    --add-data "src;src" ^
    --hidden-import selenium ^
    --hidden-import webdriver_manager ^
    --hidden-import apscheduler ^
    --hidden-import tweepy ^
    main.py

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo The executable is located at: dist\TwitterAutoComment.exe
echo.
echo To use it:
echo 1. Copy TwitterAutoComment.exe to a new folder
echo 2. Copy config.json to the same folder
echo 3. Copy the 'data' folder with your images
echo 4. Run TwitterAutoComment.exe
echo.

pause
