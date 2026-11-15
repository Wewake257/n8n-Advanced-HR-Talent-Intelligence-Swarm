@echo off
title TalentPulse-AI Executive Cockpit
echo ========================================================
echo  Starting TalentPulse-AI Executive Cockpit (Streamlit)
echo  URL: http://localhost:8501
echo ========================================================
cd /d "%~dp0"
"d:\Resume\projects\.venv\Scripts\python.exe" -m streamlit run app\main.py --server.port 8501
pause
