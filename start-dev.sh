#!/bin/bash

# Script to start both backend and frontend in development mode
# This creates two windows/tabs to run both services

echo "Starting Contact Management App..."
echo ""

# Check if backend/.env exists
if [ ! -f "backend/.env" ]; then
    echo "⚠️  backend/.env not found. Creating from .env.example..."
    cp backend/.env.example backend/.env
    echo "✓ backend/.env created. Please edit it with your MongoDB URI."
    echo ""
fi

# Function to start backend
start_backend() {
    echo "Starting Backend Server..."
    cd backend
    npm start
}

# Function to start frontend
start_frontend() {
    sleep 5
    echo "Starting Frontend Server..."
    cd frontend
    npm start
}

# Check if running on macOS or Linux
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS - use open to create new Terminal windows
    open -a Terminal -n --args "cd \"$(pwd)\" && start_backend"
    open -a Terminal -n --args "cd \"$(pwd)\" && start_frontend"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux - use gnome-terminal or xterm
    if command -v gnome-terminal &> /dev/null; then
        gnome-terminal -- bash -c "cd \"$(pwd)\" && start_backend"
        gnome-terminal -- bash -c "cd \"$(pwd)\" && start_frontend"
    else
        xterm -e "cd \"$(pwd)\" && start_backend" &
        xterm -e "cd \"$(pwd)\" && start_frontend" &
    fi
else
    # Fallback - run sequentially
    echo "Running in current terminal (both will run sequentially)..."
    start_backend
fi

echo ""
echo "Applications starting..."
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:3000"
