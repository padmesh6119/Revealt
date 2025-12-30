@echo off
echo 🧠 Revealt - Starting GUI...
python revealt_gui.py
if errorlevel 1 (
    echo.
    echo ❌ Python not found! Please install Python 3.7+ from python.org
    echo    Then run this file again.
    pause
)
