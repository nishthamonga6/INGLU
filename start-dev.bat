@echo off
REM Script to start both backend and frontend in development mode

echo Starting Contact Management App...
echo.

REM Check if backend\.env exists
if not exist "backend\.env" (
    echo ⚠ backend\.env not found. Creating from .env.example...
    copy backend\.env.example backend\.env
    echo ✓ backend\.env created. Please edit it with your MongoDB URI.
    echo.
)

echo Opening two new command windows...
echo.

REM Start backend in a new window
start "Contact Management - Backend (Node)" cmd /k "cd backend && npm start"

REM Wait a moment then start frontend
timeout /t 5 /nobreak

REM Start frontend in a new window
start "Contact Management - Frontend (React)" cmd /k "cd frontend && npm start"

echo.
echo Applications starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
