@echo off
echo ========================================
echo AI Rural Healthcare Assistant - Backend
echo ========================================
echo.

echo Step 1: Installing minimal dependencies...
pip install fastapi uvicorn pydantic

echo.
echo Step 2: Starting backend server...
echo Backend will run at: http://localhost:8000
echo API Docs at: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

python backend\api\simple_main.py
