#!/bin/bash
# Initialize git repository for Contact Management App

echo "Initializing Git repository..."

git init
git add .
git commit -m "Initial commit: Complete MERN Contact Management Application

- Backend: Express.js server with MongoDB integration
- Frontend: React web interface
- Full CRUD functionality for contacts
- Form validation (client & server)
- Search and filtering capabilities
- Responsive design
- Docker support
- Deployment ready"

echo "✓ Git repository initialized"
echo ""
echo "To add a remote:"
echo "git remote add origin <github-url>"
echo "git branch -M main"
echo "git push -u origin main"
