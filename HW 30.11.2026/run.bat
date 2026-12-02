@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    py -m venv .venv
    if errorlevel 1 (
        echo Could not create the virtual environment. Install Python 3.10 or newer first.
        pause
        exit /b 1
    )
)

echo Installing dependencies...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo Dependency installation failed.
    pause
    exit /b 1
)

echo Applying database migrations...
".venv\Scripts\python.exe" manage.py migrate
if errorlevel 1 (
    pause
    exit /b 1
)

echo Loading example poems...
".venv\Scripts\python.exe" manage.py seed_poems

echo Starting development server...
".venv\Scripts\python.exe" manage.py runserver
pause
