@echo off
cd /d %~dp0
echo Starting Online Shop API...
venv\Scripts\python.exe -m uvicorn test_api.main:app --reload
pause