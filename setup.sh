#!/bin/bash

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}=== Contact Management App Setup ===${NC}\n"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo -e "${RED}Node.js is not installed. Please install Node.js first.${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Node.js is installed${NC}"

# Backend setup
echo -e "\n${YELLOW}Setting up Backend...${NC}"
cd backend

if [ -f ".env" ]; then
    echo -e "${YELLOW}⚠ .env file already exists. Skipping .env creation.${NC}"
else
    echo -e "${YELLOW}Creating .env file...${NC}"
    cp .env.example .env
    echo -e "${GREEN}✓ .env file created. Please edit it with your MongoDB URI.${NC}"
fi

echo -e "${YELLOW}Installing backend dependencies...${NC}"
npm install

echo -e "${GREEN}✓ Backend setup complete${NC}"

# Frontend setup
echo -e "\n${YELLOW}Setting up Frontend...${NC}"
cd ../frontend

echo -e "${YELLOW}Installing frontend dependencies...${NC}"
npm install

echo -e "${GREEN}✓ Frontend setup complete${NC}"

echo -e "\n${GREEN}=== Setup Complete ===${NC}"
echo -e "${YELLOW}To start the application:${NC}\n"
echo -e "${GREEN}Terminal 1 - Backend:${NC}"
echo "  cd backend"
echo "  npm start"
echo -e "\n${GREEN}Terminal 2 - Frontend:${NC}"
echo "  cd frontend"
echo "  npm start"
echo -e "\n${GREEN}Or use Docker:${NC}"
echo "  docker-compose up"
echo ""
