# MongoDB Connection String Configuration

## Option 1: MongoDB Atlas (Cloud - Recommended)

### Steps:

1. Go to: https://www.mongodb.com/cloud/atlas
2. Click "Try Free"
3. Create account with email
4. Fill in organization name and project
5. Click "Create Organization"
6. Select "Create Project"
7. Name your project and create
8. Click "Create Deployment"
9. Choose "M0 Free" tier
10. Keep defaults and click "Create Cluster"
11. Wait 5-10 minutes for cluster to be ready
12. Click "Connect"
13. Choose "Drivers" → "Node.js"
14. Copy connection string
15. Replace `<password>` with your MongoDB Atlas password
16. Replace `username` with your username

### Example:

```
MONGODB_URI=mongodb+srv://admin:mypassword123@cluster0.abc123.mongodb.net/contact_management?retryWrites=true&w=majority
```

---

## Option 2: Local MongoDB

### macOS (using Homebrew):

```bash
# Install MongoDB
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB service
brew services start mongodb-community

# Connection string for .env
MONGODB_URI=mongodb://localhost:27017/contact_management
```

### Windows:

1. Download: https://www.mongodb.com/try/download/community
2. Run installer
3. Follow installation wizard
4. MongoDB will run as Windows Service
5. Use connection string: `mongodb://localhost:27017/contact_management`

### Linux (Ubuntu):

```bash
# Install MongoDB
sudo apt-get install -y mongodb

# Start MongoDB
sudo systemctl start mongodb

# Connection string
MONGODB_URI=mongodb://localhost:27017/contact_management
```

---

## MongoDB Atlas IP Whitelist Setup

If using MongoDB Atlas:

1. Go to MongoDB Atlas dashboard
2. Click "Network Access"
3. Click "Add IP Address"
4. Click "Allow Access from Anywhere"
5. Enter `0.0.0.0/0` (allows all IPs - for development)
6. Click "Confirm"

⚠️ For production, restrict to your server IP only.

---

## Test MongoDB Connection

### Using MongoDB Compass (GUI):

1. Download: https://www.mongodb.com/products/compass
2. Paste connection string
3. Click "Connect"

### Using MongoDB Shell:

```bash
# macOS/Linux
mongosh "your-connection-string-here"

# Windows
mongosh.exe "your-connection-string-here"
```

---

## Environment File (.env) Example

### For MongoDB Atlas:

```
MONGODB_URI=mongodb+srv://admin:password@cluster0.mongodb.net/contact_management?retryWrites=true&w=majority
PORT=5000
NODE_ENV=development
```

### For Local MongoDB:

```
MONGODB_URI=mongodb://localhost:27017/contact_management
PORT=5000
NODE_ENV=development
```

---

## Verify MongoDB Connection

From the backend directory:

```bash
node
> const mongoose = require('mongoose');
> mongoose.connect('your-mongodb-uri')
> // If no error, connection successful!
```

---

✅ **You're all set! Start your servers and begin adding contacts.**
