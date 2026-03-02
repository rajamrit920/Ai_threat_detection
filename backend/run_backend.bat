@echo off
echo Starting Backend Server...
echo.
echo Make sure MongoDB is running on localhost:27017
echo.
cd /d "%~dp0"
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
pause

