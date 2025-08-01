@echo off
REM LibraryPro Windows Launcher Script
title LibraryPro Management System

echo ========================================
echo   LibraryPro Management System
echo ========================================
echo.

REM Navigate to project root
cd /d "%~dp0\.."

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

echo Starting LibraryPro...
python launcher.py

echo.
echo LibraryPro closed.
pause
