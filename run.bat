@echo off
title EchoCursor - Audio Transcription

echo ========================================
echo Starting EchoCursor...
echo ========================================
echo.

python echocursor.py

if errorlevel 1 (
    echo.
    echo ERROR: Application crashed or failed to start
    echo.
    pause
)

