@echo off
REM Colors are not easily available in batch, so we'll just use plain text

echo === Contact Management App Setup ===
echo.

REM Check if Node.js is installed
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Node.js is not installed. Please install Node.js first.
    exit /b 1
)

echo ✓ Node.js is installed
echo.

REM Backend setup
echo Setting up Backend...
cd backend

if exist ".env" (
    echo ⚠ .env file already exists. Skipping .env creation.
) else (
    echo Creating .env file...
    copy .env.example .env
    echo ✓ .env file created. Please edit it with your MongoDB URI.
)

echo Installing backend dependencies...
call npm install

echo ✓ Backend setup complete
echo.

REM Frontend setup
echo Setting up Frontend...
cd ..\frontend

echo Installing frontend dependencies...
call npm install

echo ✓ Frontend setup complete
echo.

echo === Setup Complete ===
echo.
echo To start the application:
echo.
echo Terminal 1 - Backend:
echo   cd backend
echo   npm start
echo.
echo Terminal 2 - Frontend:
echo   cd frontend
echo   npm start
echo.
echo Or use Docker:
echo   docker-compose up
echo.
