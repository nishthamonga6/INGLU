# Deployment Guide - Contact Management App

## Deployment Options

### 1. **Render.com** (Recommended - Easiest)

#### Deploy Backend:

1. Create a free account on [render.com](https://render.com/)
2. Create a new **Web Service**
3. Connect your GitHub repository
4. Configure:
   - **Name**: contact-management-backend
   - **Environment**: Node
   - **Build Command**: `npm install`
   - **Start Command**: `node server.js`
   - **Plan**: Free
5. Add Environment Variables:
   - `MONGODB_URI`: Your MongoDB connection string
   - `PORT`: 5000
   - `NODE_ENV`: production
6. Click **Deploy**
7. Copy your backend URL (e.g., `https://contact-backend.onrender.com`)

#### Deploy Frontend:

1. Build the frontend locally:
   ```bash
   cd frontend
   npm run build
   ```
2. Create a new **Static Site** on Render
3. Connect GitHub repo
4. Configure:
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `build`
5. Add Environment Variables:
   - `REACT_APP_API_URL`: Your Render backend URL
6. Click **Deploy**

---

### 2. **Vercel** (Frontend) + Railway (Backend)

#### Deploy Backend on Railway:

1. Go to [railway.app](https://railway.app/)
2. Create account and click "Create New Project"
3. Select "GitHub Repo"
4. Connect your GitHub repo
5. Add variables:
   - `MONGODB_URI`
   - `PORT`
6. Railway automatically deploys

#### Deploy Frontend on Vercel:

1. Go to [vercel.com](https://vercel.com/)
2. Click "Import Project"
3. Select GitHub repo
4. Add environment variable:
   - `REACT_APP_API_URL`: Your Railway backend URL
5. Deploy!

---

### 3. **Heroku** (No Longer Free - Alternative)

Heroku discontinued free tier, but you can use Render instead.

---

### 4. **AWS (Advanced)**

Using EC2 and RDS for more control:

1. Create EC2 instance
2. SSH into instance
3. Install Node.js and Git
4. Clone your repo
5. Configure environment variables
6. Use PM2 for process management:
   ```bash
   npm install -g pm2
   pm2 start server.js
   pm2 save
   ```
7. Use Elastic Beanstalk or configure Nginx reverse proxy
8. Use CloudFront for frontend distribution

---

## MongoDB Setup

### Using MongoDB Atlas (Cloud - Recommended):

1. Go to [mongodb.com/cloud/atlas](https://mongodb.com/cloud/atlas)
2. Create free account
3. Create a new cluster (M0 free tier)
4. Wait for cluster to be ready (~10 min)
5. Click **"Connect"**
6. Choose **"Connect your application"**
7. Copy connection string
8. Replace `<password>` and `<username>`
9. Use this as your `MONGODB_URI`

### Using Local MongoDB:

1. Install MongoDB
2. Start MongoDB service
3. Use connection string: `mongodb://localhost:27017/contact_management`

---

## Environment Variables Checklist

### Backend (.env)

- [ ] `MONGODB_URI` - Database connection string
- [ ] `PORT` - Server port (usually 5000)
- [ ] `NODE_ENV` - Set to "production" for deployed version

### Frontend (.env)

- [ ] `REACT_APP_API_URL` - Backend API URL

---

## Post-Deployment Testing

1. Visit frontend URL
2. Add a test contact
3. Check if it appears in the list
4. Edit the contact
5. Delete the contact
6. Test search functionality

---

## Monitoring & Debugging

### View Logs:

**Render:**

- Go to service dashboard
- Click "Logs" tab
- Real-time logs appear

**Railway:**

- Click on deployment
- Logs visible on right panel

**Vercel:**

- Click deployment
- Go to "Logs" tab

---

## Common Deployment Issues

### Issue: "Cannot find module"

- **Solution**: Ensure `npm install` is run
- Check `package.json` has all dependencies

### Issue: "MongoDB connection error"

- **Solution**:
  - Verify MONGODB_URI is correct
  - Check IP whitelist in MongoDB Atlas (allow all IPs: 0.0.0.0/0)
  - Ensure database credentials are correct

### Issue: "CORS errors"

- **Solution**: Backend is configured with CORS enabled
- Check backend URL in `REACT_APP_API_URL`

### Issue: "Port already in use"

- **Solution**: Change PORT in .env
- Or kill process using the port

---

## Performance Tips

1. **Enable Compression**: Already in Express
2. **Use CDN**: Render/Vercel provide this
3. **Database Indexing**: MongoDB creates indexes automatically
4. **Lazy Loading**: Can be added to React components
5. **Code Splitting**: React-scripts handles this

---

## Security Considerations

1. ✅ **CORS configured**
2. ✅ **Input validation** on both client & server
3. ✅ **Error messages don't expose sensitive info**
4. ⚠️ **TODO**: Add authentication (JWT tokens)
5. ⚠️ **TODO**: Add rate limiting
6. ⚠️ **TODO**: Use HTTPS (automatically with Render/Vercel)

---

## Next Steps for Production

1. Add authentication system
2. Add user accounts and role-based access
3. Add rate limiting
4. Set up automated backups
5. Set up monitoring and alerts
6. Add integration tests
7. Set up CI/CD pipeline

---

## Useful Links

- Render Docs: https://render.com/docs
- Railway Docs: https://docs.railway.app/
- Vercel Docs: https://vercel.com/docs
- MongoDB Atlas: https://www.mongodb.com/cloud/atlas
- GitHub: https://github.com/

---

## Support

If deployment fails:

1. Check all environment variables are set
2. Review deployment logs
3. Ensure GitHub repo is public or deploy token is set
4. Try deploying specific folder if monorepo issues occur

---

**Happy deploying! 🚀**
