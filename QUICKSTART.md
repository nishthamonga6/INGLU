# Quick Start Guide - Contact Management App

## Prerequisites

- Node.js v14+ ([Download](https://nodejs.org/))
- MongoDB Atlas account (free tier available) or local MongoDB
- Git (optional)

## Option 1: Quick Setup (Recommended for Development)

### macOS/Linux:

```bash
chmod +x setup.sh
./setup.sh
```

### Windows:

```bash
setup.bat
```

This will:

1. Check Node.js installation
2. Install backend dependencies
3. Install frontend dependencies
4. Create `.env` file from template

### Then, in two separate terminals:

**Terminal 1 - Backend:**

```bash
cd backend
npm start
```

**Terminal 2 - Frontend:**

```bash
cd frontend
npm start
```

Visit `http://localhost:3000` in your browser.

---

## Option 2: Docker Setup

### Prerequisites

- Docker & Docker Compose installed

### Run:

```bash
docker-compose up
```

Visit `http://localhost:3000` in your browser.

---

## Option 3: Manual Setup

### Backend:

```bash
cd backend
npm install
# Create .env file and add MongoDB URI
npm start
```

### Frontend (in another terminal):

```bash
cd frontend
npm install
npm start
```

---

## Environment Variables

### Backend (.env)

```
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/contact_management
PORT=5000
NODE_ENV=development
```

### Get MongoDB URI:

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free account
3. Create a new cluster
4. Get your connection string
5. Replace username, password, and cluster name

---

## Troubleshooting

### Port Already in Use

- Backend: Change `PORT` in `.env` (default: 5000)
- Frontend: Set environment variable: `PORT=3001 npm start`

### MongoDB Connection Error

- Check `.env` file has correct MONGODB_URI
- Ensure MongoDB URI is valid
- Check IP whitelist in MongoDB Atlas

### Dependencies Installation Failed

```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules
rm -rf node_modules

# Reinstall
npm install
```

---

## Deployment

### Quick Deploy to Render

1. **Backend**:
   - Push backend folder to GitHub
   - Go to [Render](https://render.com/)
   - Create new "Web Service"
   - Connect GitHub repo
   - Set build command: `npm install`
   - Set start command: `npm start`
   - Add environment variables from `.env`
   - Deploy

2. **Frontend**:
   - Build: `npm run build`
   - Deploy `build` folder to [Netlify](https://netlify.com/) or [Vercel](https://vercel.com/)
   - Set `REACT_APP_API_URL` to your Render backend URL

---

## Testing the API

Use tools like Postman or curl:

```bash
# Get all contacts
curl http://localhost:5000/api/contacts

# Create contact
curl -X POST http://localhost:5000/api/contacts \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0123",
    "address": "123 Main St",
    "city": "New York",
    "category": "Work"
  }'
```

---

## Support

For issues:

1. Check the README.md for detailed documentation
2. Review console logs for error messages
3. Ensure all prerequisites are installed
4. Verify MongoDB connection string

---

Happy coding! 🚀
