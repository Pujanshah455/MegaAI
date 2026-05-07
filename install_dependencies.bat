@echo off
echo ========================================
echo   MegaAI - Installing Dependencies
echo ========================================
echo.
echo This will install all required Python packages...
echo.
pause

echo Installing Flask API dependencies...
pip install -r requirements_api.txt

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo You can now run: start_megaai.bat
echo.
pause
