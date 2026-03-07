@echo off
REM AQI Prediction Analysis Runner (Windows)
REM Code developed by: Moupriyo Jana
REM Last updated: 2025

echo ==========================================
echo AQI Prediction Analysis
echo Code developed by: Moupriyo Jana
echo Last updated: 2025
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt

REM Run main analysis
echo.
echo Running AQI prediction analysis...
python main.py

REM Deactivate virtual environment
call venv\Scripts\deactivate.bat

echo.
echo ==========================================
echo Analysis complete!
echo ==========================================
pause
