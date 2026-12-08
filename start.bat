@echo off
REM Smart Pollution Navigation Map - Start Servers (Windows)

echo ==========================================
echo Starting Smart Pollution Navigation Map
echo ==========================================
echo.

if not exist "backend\.env" (
    echo [!] backend\.env not found. Creating from backend\.env.example
    copy "backend\.env.example" "backend\.env" >nul
    if errorlevel 1 (
        echo X Failed to create backend\.env from backend\.env.example
        pause
        exit /b 1
    )
    echo [!] Created backend\.env from backend\.env.example
    echo [!] Edit backend\.env with your credentials before using sensitive services
)

echo Starting Backend Server...
echo Backend URL: http://localhost:5000
echo.

REM Start backend in a new window
cd backend
start "Backend - Flask" cmd /k "venv\Scripts\activate.bat && python run.py"
cd ..

timeout /t 2 /nobreak

echo Starting Frontend Server...
echo Frontend URL: http://localhost:3000
echo.

REM Ensure frontend/.env.local exists
if not exist "frontend\.env.local" (
    echo [!] frontend\.env.local not found. Creating default frontend\.env.local
    cd frontend
    (echo REACT_APP_API_URL=http://localhost:5000/api
    echo REACT_APP_GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here) > .env.local
    cd ..
    echo [!] Created frontend\.env.local. Edit it with your Google Maps API key if needed.
)

REM Start frontend in a new window
cd frontend
start "Frontend - React" cmd /k "npm start"
cd ..

echo.
echo ==========================================
echo Both servers are starting...
echo ==========================================
echo.
echo Backend (Flask)   : http://localhost:5000
echo Frontend (React)  : http://localhost:3000
echo.
echo Check the terminal windows that opened above.
echo.
pause
