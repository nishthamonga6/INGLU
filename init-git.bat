@echo off
REM Initialize git repository for Contact Management App

echo Initializing Git repository...
echo.

git init
git add .
git commit -m "Initial commit: Complete MERN Contact Management Application - Backend: Express.js server with MongoDB integration - Frontend: React web interface - Full CRUD functionality for contacts - Form validation - Search and filtering - Responsive design - Docker support - Deployment ready"

echo ✓ Git repository initialized
echo.
echo To add a remote:
echo git remote add origin ^<github-url^>
echo git branch -M main
echo git push -u origin main
