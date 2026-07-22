@echo off
echo ========================================
echo   WhatsApp Chat Analyzer
echo ========================================
echo.

call .whatsapp\Scripts\Activate.bat

echo Virtual environment activated.
echo Starting Streamlit app...
streamlit run app/main.py
