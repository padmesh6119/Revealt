@echo off
title Revealt Installer
color 0A

echo.
echo  ██████╗ ███████╗██╗   ██╗███████╗ █████╗ ██╗  ████████╗
echo  ██╔══██╗██╔════╝██║   ██║██╔════╝██╔══██╗██║  ╚══██╔══╝
echo  ██████╔╝█████╗  ██║   ██║█████╗  ███████║██║     ██║   
echo  ██╔══██╗██╔══╝  ╚██╗ ██╔╝██╔══╝  ██╔══██║██║     ██║   
echo  ██║  ██║███████╗ ╚████╔╝ ███████╗██║  ██║███████╗██║   
echo  ╚═╝  ╚═╝╚══════╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝   
echo.
echo                    File Type Analyzer
echo                  Revealing True Identities
echo.
echo ================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found!
    echo.
    echo 📥 Please install Python 3.7+ from:
    echo    https://python.org/downloads
    echo.
    echo ✅ Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    start https://python.org/downloads
    exit /b 1
)

echo ✅ Python found!
python --version

echo.
echo 🚀 Starting Revealt GUI...
echo.

REM Run the standalone version
python revealt_standalone.py

if errorlevel 1 (
    echo.
    echo ❌ Error running Revealt!
    echo 💡 Try running as administrator
    echo.
    pause
)

echo.
echo 👋 Thanks for using Revealt!
timeout /t 3 >nul