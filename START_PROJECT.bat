@echo off
echo ============================================
echo AI RURAL HEALTHCARE ASSISTANT
echo ============================================
echo.
echo This will start both Backend and Frontend
echo.

echo Step 1: Installing dependencies...
pip install fastapi uvicorn pydantic streamlit

echo.
echo Step 2: Starting Backend...
start cmd /k "python backend\api\simple_main.py"

timeout /t 3 /nobreak >nul

echo.
echo Step 3: Starting Frontend...
start cmd /k "streamlit run app.py"

echo.
echo ============================================
echo SYSTEM STARTED!
echo ============================================
echo Backend: http://localhost:8000
echo Frontend: http://localhost:8501
echo API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit this window...
pause >nul
