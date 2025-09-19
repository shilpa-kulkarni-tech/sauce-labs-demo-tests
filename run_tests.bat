@echo off
REM Sauce Labs Demo App Test Automation - Windows Script

echo [INFO] Setting up test environment...

REM Check if virtual environment exists
if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo [INFO] Installing dependencies...
pip install -r requirements.txt

REM Create directories
if not exist "screenshots" mkdir screenshots
if not exist "reports" mkdir reports
if not exist "allure-results" mkdir allure-results

REM Check environment variables
if "%BROWSERSTACK_USERNAME%"=="" (
    echo [WARNING] BROWSERSTACK_USERNAME not set
    echo [WARNING] Please set your BrowserStack credentials:
    echo [WARNING] set BROWSERSTACK_USERNAME=your_username
    echo [WARNING] set BROWSERSTACK_ACCESS_KEY=your_access_key
)

if "%BROWSERSTACK_ACCESS_KEY%"=="" (
    echo [WARNING] BROWSERSTACK_ACCESS_KEY not set
)

REM Set default platform
set PLATFORM=%1
if "%PLATFORM%"=="" set PLATFORM=android

echo [INFO] Running tests on %PLATFORM%...

REM Run tests
pytest tests/ --platform=%PLATFORM% --alluredir=allure-results --html=reports/report_%PLATFORM%.html --self-contained-html -v

REM Generate Allure report if available
where allure >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [INFO] Generating Allure report...
    allure generate allure-results --clean -o allure-report
    echo [INFO] Allure report generated in allure-report\ directory
) else (
    echo [WARNING] Allure command not found. Install Allure for detailed reports.
)

echo [INFO] Test execution completed!
echo [INFO] HTML Report: reports\report_%PLATFORM%.html
echo [INFO] Screenshots: screenshots\

REM Deactivate virtual environment
call venv\Scripts\deactivate.bat

pause
