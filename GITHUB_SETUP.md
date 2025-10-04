# GitHub Setup for Voice Bot Deployment

## Step 1: Create GitHub Repository
1. **Go to**: [GitHub.com](https://github.com)
2. **Sign in** or create account
3. **Click "New repository"**
4. **Name it**: `voicebot-100x-interview`
5. **Make it Public** (for free hosting)
6. **Click "Create repository"**

## Step 2: Upload Files
1. **Download Git**: [Git for Windows](https://git-scm.com/download/win)
2. **Open Command Prompt** in your project folder
3. **Run these commands**:
   ```bash
   git init
   git add .
   git commit -m "Voice bot for 100x interview"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/voicebot-100x-interview.git
   git push -u origin main
   ```

## Step 3: Deploy to Railway
1. **Go to**: [Railway.app](https://railway.app)
2. **Sign up** with GitHub
3. **Click "New Project"**
4. **Select "Deploy from GitHub repo"**
5. **Choose your repository**
6. **Deploy automatically!**

## Step 4: Get Your URL
- Railway will give you a URL like: `https://voicebot-100x-interview-production.up.railway.app`
- This is your submission URL!

## Alternative: Quick Upload
If Git is too complex:
1. **Create GitHub repo** (as above)
2. **Click "uploading an existing file"**
3. **Drag and drop** all your files:
   - `app.py`
   - `requirements.txt`
   - `Procfile`
   - `runtime.txt`
   - `templates/` folder
4. **Commit changes**
5. **Deploy to Railway** (as above)
