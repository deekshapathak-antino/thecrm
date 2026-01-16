# Deployment Guide - CRM HRMS Portal

## Quick Deploy to Render (Free Hosting)

### Step 1: Create Render Account
1. Go to https://render.com
2. Sign up for a free account (GitHub login recommended)

### Step 2: Create New Web Service
1. Click "New +" → "Web Service"
2. Connect your GitHub repository (or use the render.yaml file)
3. Or manually configure:
   - **Name**: crm-hrms-portal
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements-prod.txt && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn hrms_lite.wsgi:application`

### Step 3: Set Environment Variables
Add these in Render dashboard:
- `SECRET_KEY`: Generate a secure key (you can use: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`)
- `DEBUG`: `False`
- `ALLOWED_HOSTS`: `your-app-name.onrender.com` (Render will provide this)
- `DATABASE_URL`: (Optional - Render provides PostgreSQL automatically if you add a database)

### Step 4: Add PostgreSQL Database (Optional but Recommended)
1. In Render dashboard, click "New +" → "PostgreSQL"
2. Create a free PostgreSQL database
3. Copy the Internal Database URL
4. Add it as `DATABASE_URL` environment variable in your web service

### Step 5: Deploy
1. Click "Create Web Service"
2. Wait for build to complete (5-10 minutes)
3. Your app will be live at: `https://your-app-name.onrender.com`

## Alternative: Deploy to Railway

1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway will auto-detect Django and deploy
6. Add environment variables in Railway dashboard
7. Your app will be live automatically

## Notes
- Free tier on Render may spin down after 15 minutes of inactivity
- First request after spin-down may take 30-60 seconds
- For always-on hosting, consider Railway or upgrade Render plan
