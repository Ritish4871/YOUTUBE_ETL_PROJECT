@echo off
setlocal
cd /d "%~dp0"

echo ========================================
echo        MediaPulse ETL Pipeline
echo ========================================

where py >nul 2>nul
if errorlevel 1 (
    echo Python launcher was not found. Install Python 3.10 or newer and try again.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    py -m venv .venv
    if errorlevel 1 goto :error
)

echo Installing required package(s)...
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo Running ETL pipeline...
.venv\Scripts\python.exe src\pipeline.py
if errorlevel 1 goto :error

echo.
echo Done. Check the outputs folder for SQL reports.
pause
exit /b 0

:error
echo.
echo The project did not complete. Read the error message above.
pause
exit /b 1
