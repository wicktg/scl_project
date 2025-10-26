@echo off
REM ============================================
REM Library Management System - Windows Installer
REM Class 12 Computer Science Project
REM ============================================

color 0A
title Library Management System - Installation

echo.
echo ====================================================
echo     LIBRARY MANAGEMENT SYSTEM - INSTALLER
echo     Class 12 Computer Science Project
echo ====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.x from https://www.python.org/
    echo.
    pause
    exit /b 1
)

echo [1/3] Python found!
python --version
echo.

REM Install required packages
echo [2/3] Installing required Python packages...
echo.
pip install mysql-connector-python
if errorlevel 1 (
    echo.
    echo [ERROR] Failed to install packages
    echo Please check your internet connection and try again
    echo.
    pause
    exit /b 1
)

echo.
echo [3/3] Installation complete!
echo.
echo ====================================================
echo NEXT STEPS:
echo ====================================================
echo.
echo 1. Make sure MySQL Server is running
echo.
echo 2. Run the database/library.sql file in MySQL:
echo    - Open MySQL Workbench
echo    - File ^> Open SQL Script ^> library.sql
echo    - Execute the script
echo.
echo 3. Update your MySQL password in src\db_connect.py:
echo    - Open src\db_connect.py
echo    - Update the 'password' field in DB_CONFIG
echo.
echo 4. Run the application:
echo    - cd src
echo    - python main.py
echo.
echo ====================================================
echo.
echo For detailed instructions, see QUICK_START.md
echo.
pause
