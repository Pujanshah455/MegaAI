@echo off
REM ============================================
REM Install All Dependencies for MegaAI
REM ============================================

echo.
echo ============================================
echo    Installing MegaAI Dependencies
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

echo [1/4] Python version:
python --version
echo.

echo [2/4] Upgrading pip...
python -m pip install --upgrade pip
echo.

echo [3/4] Installing all dependencies...
echo This may take 5-10 minutes depending on your internet speed.
echo.
pip install -r requirements.txt
echo.

echo [4/4] Checking installation...
echo.
python -c "import streamlit; print('✓ Streamlit:', streamlit.__version__)"
python -c "import flask; print('✓ Flask:', flask.__version__)"
python -c "import sklearn; print('✓ Scikit-learn:', sklearn.__version__)"
python -c "import pandas; print('✓ Pandas:', pandas.__version__)"
python -c "import numpy; print('✓ NumPy:', numpy.__version__)"
echo.

echo ============================================
echo Installation Complete!
echo ============================================
echo.
echo Next steps:
echo 1. Run: launch_megaai.bat
echo 2. Open: index.html in your browser
echo 3. Click any tool to launch it!
echo.
pause
