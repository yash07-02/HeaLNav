@echo off
REM Smart Pollution Navigation Map - Quick Start Setup (Windows)

echo ==========================================
echo Smart Pollution Navigation Map
echo Quick Start Setup
echo ==========================================
echo.

REM Check prerequisites
echo Checking prerequisites...

python --version >nul 2>&1
if errorlevel 1 (
    echo X Python not found
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)
echo [OK] Python found

node --version >nul 2>&1
if errorlevel 1 (
    echo X Node.js not found
    echo Please install Node.js 16+ from https://nodejs.org
    pause
    exit /b 1
)
echo [OK] Node.js found

echo.
echo ==========================================
echo Setting up Backend...
echo ==========================================

cd backend

if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

echo Installing Python dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt

if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
    echo [!] Edit backend\.env with your credentials:
    echo   - MONGODB_URI
    echo   - GOOGLE_MAPS_API_KEY
    echo   - GOOGLE_PLACES_API_KEY
)

cd ..

echo.
echo ==========================================
echo Setting up Frontend...
echo ==========================================

cd frontend

echo Installing Node dependencies...
call npm install

if not exist ".env.local" (
    echo Creating .env.local file...
    (
        echo REACT_APP_API_URL=http://localhost:5000/api
        echo # Optional: use OpenStreetMap/Nominatim and OSRM by default
        echo REACT_APP_GOOGLE_MAPS_API_KEY=your_key_here
    ) > .env.local
    echo [!] Edit frontend\.env.local with your Google Maps API key if needed
)

cd ..

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo [OK] Backend setup complete
echo [OK] Frontend setup complete
echo.
echo Next steps:
echo 1. Configure credentials in backend\.env
echo 2. Configure API key in frontend\.env.local
echo 3. Start MongoDB (if using local installation)
echo 4. Run start.bat to start both servers
echo.
echo For detailed instructions, see SETUP.md
echo.
pause
