@echo off
cd /d %~dp0

echo ====================================
echo       ONLINE SHOP API TESTS
echo ====================================

echo.
echo [1/3] Running API tests...

venv\Scripts\python.exe -m pytest test_api\test_api.py -v --html=docs\test_report.html --self-contained-html

if errorlevel 1 (
    echo.
    echo Tests failed. Word report will not be generated.
    pause
    exit /b 1
)

echo.
echo [2/3] Generating Word documentation...

venv\Scripts\python.exe generate_report.py

if errorlevel 1 (
    echo Word report generation failed.
    pause
    exit /b 1
)

echo.
echo [3/3] Reports successfully generated!
echo HTML: docs\test_report.html
echo WORD: docs\OnlineShopAPI_Test_Documentation.docx

pause