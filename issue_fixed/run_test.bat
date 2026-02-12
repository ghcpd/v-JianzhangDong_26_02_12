@echo off
REM Setup and run tests script for Windows

echo Creating virtual environment...
python -m venv .venv

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip setuptools wheel

echo Installing dependencies...
pip install -r requirements.txt

echo Creating logs directory...
if not exist logs mkdir logs

echo Running tests...
python auto_test.py

pause
