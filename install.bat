@echo off
echo ========================================
echo EchoCursor Installation Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/3] Checking Python version...
python --version

echo.
echo [2/3] Installing dependencies...
echo This may take a few minutes...
python -m pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check the error messages above
    pause
    exit /b 1
)

echo.
echo [3/3] Setup complete!
echo.
echo ========================================
echo Installation Successful!
echo ========================================
echo.
echo To run EchoCursor:
echo   1. Double-click run.bat
echo   2. Or run: python echocursor.py
echo.
echo First-time users:
echo   - The Whisper model will download on first use
echo   - This is about 150MB and only happens once
echo   - Make sure you have a stable internet connection
echo.
pause

