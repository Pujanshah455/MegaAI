@echo off
REM ============================================
REM MegaAI - Launch All Tools
REM ============================================

echo.
echo ============================================
echo    MegaAI - Unified AI System Launcher
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Checking Python installation...
python --version
echo.

echo [2/3] Starting all AI tools...
echo.
echo This will launch 9 AI tools on different ports:
echo   - Health Assistant      : http://localhost:8501
echo   - Finance Advisor       : http://localhost:8510
echo   - Stock Price Predictor : http://localhost:8503
echo   - Spam Detection        : http://localhost:8504
echo   - Resume Screening      : http://localhost:8505
echo   - Image Caption Gen     : http://localhost:8506
echo   - Astro-AI Kundli       : http://localhost:8507
echo   - AI Chatbot            : http://localhost:8508
echo   - Sentiment Analysis    : http://localhost:8509
echo   - Flask API Server      : http://localhost:5000
echo.

echo Starting launcher...
python launch_all_tools.py

echo.
echo ============================================
echo All tools have been stopped.
echo ============================================
pause
