@echo off
echo ========================================
echo AI Rural Healthcare Assistant - Frontend
echo ========================================
echo.

echo Installing Streamlit...
pip install streamlit

echo.
echo Starting frontend...
echo Frontend will open at: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run app.py
