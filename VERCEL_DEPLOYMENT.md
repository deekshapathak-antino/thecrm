# 🚀 Deploy Django CRM Portal to Vercel

## Prerequisites

1. **GitHub Account** - Your code must be in a GitHub repository
2. **Vercel Account** - Sign up at https://vercel.com (free)
3. **Database** - For production, use an external database (SQLite won't work on Vercel)

## Step-by-Step Deployment Guide

### Step 1: Push Code to GitHub

```bash
cd /home/deeksha/Downloads/crm/Deekshaaaa

# Initialize git if not already done
git init
git add .
git commit -m "Initial commit - Ready for Vercel deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

### Step 2: Set Up External Database (Required)

**Vercel's serverless environment doesn't support SQLite files.** You need an external database.

#### Option A: Supabase (Recommended - Free PostgreSQL)

1. Go to https://supabase.com
2. Sign up for free account
3. Create a new project
4. Go to **Settings → Database**
5. Copy the **Connection String** (URI format)
6. It looks like: `postgresql://postgres:[YOUR-PASSWORD]@db.xxxxx.supabase.co:5432/postgres`

#### Option B: ElephantSQL (Free PostgreSQL)

1. Go to https://www.elephantsql.com
2. Sign up and create a free instance
3. Copy the connection URL

#### Option C: Railway PostgreSQL (Free)

1. Go to https://railway.app
2. Create new project → Add PostgreSQL
3. Copy the DATABASE_URL

### Step 3: Deploy to Vercel

1. **Go to Vercel Dashboard**
   - Visit https://vercel.com
   - Sign in with GitHub

2. **Import Project**
   - Click **"Add New..." → "Project"**
   - Select your GitHub repository
   - Click **"Import"**

3. **Configure Project Settings**
   - **Framework Preset**: Other (or leave as auto-detected)
   - **Root Directory**: `Deekshaaaa` (or leave blank if repo root)
   - **Build Command**: Leave empty (Vercel auto-detects)
   - **Output Directory**: Leave empty

4. **Set Environment Variables**
   Click **"Environment Variables"** and add:

   ```
   SECRET_KEY=your-secret-key-here-generate-a-secure-one
   DEBUG=False
   ALLOWED_HOSTS=*.vercel.app,your-project-name.vercel.app
   DATABASE_URL=postgresql://user:password@host:5432/dbname
   ```

   **To generate SECRET_KEY:**
   ```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

5. **Deploy**
   - Click **"Deploy"**
   - Wait 2-5 minutes for build to complete

### Step 4: Run Database Migrations

After deployment, you need to run migrations on your database:

#### Option A: Using Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Link to your project
cd /home/deeksha/Downloads/crm/Deekshaaaa
vercel link

# Run migrations
vercel env pull .env.local
source venv_new/bin/activate
python manage.py migrate
```

#### Option B: Using Django Admin Endpoint

Create a temporary management endpoint or use Supabase SQL editor to create tables manually.

#### Option C: Use Supabase SQL Editor

1. Go to your Supabase project
2. Click **SQL Editor**
3. Run the SQL from your migrations

### Step 5: Collect Static Files

Static files are handled automatically by Vercel, but make sure they're collected:

The `vercel.json` is configured to serve static files from `/staticfiles/` directory.

### Step 6: Access Your Live Application

Once deployed, Vercel will provide you with:
- **Production URL**: `https://your-project-name.vercel.app`
- **Preview URLs**: For each commit

## 📋 Important Notes

### ✅ What Works on Vercel

- ✅ Django application runs as serverless functions
- ✅ Static files are served automatically
- ✅ API endpoints work correctly
- ✅ Database connections (PostgreSQL) work fine

### ⚠️ Limitations

- ❌ **SQLite doesn't work** - Use PostgreSQL or another external database
- ❌ **File uploads to local filesystem** - Use cloud storage (S3, Cloudinary, etc.)
- ❌ **Long-running processes** - Vercel functions have timeout limits
- ❌ **Scheduled tasks** - Use external cron services (Vercel Cron or external)

### 🔧 Troubleshooting

#### Issue: "Application Error" or 500 Error

1. Check Vercel logs: Go to your project → **Deployments** → Click on deployment → **Functions** tab
2. Verify environment variables are set correctly
3. Check database connection string
4. Ensure `ALLOWED_HOSTS` includes your Vercel domain

#### Issue: Static Files Not Loading

1. Make sure `collectstatic` was run (or files are in `staticfiles/`)
2. Check `vercel.json` routes configuration
3. Verify static files are committed to git

#### Issue: Database Connection Error

1. Verify `DATABASE_URL` is set correctly
2. Check database is accessible from internet (not localhost-only)
3. Ensure database credentials are correct
4. Run migrations: `python manage.py migrate`

#### Issue: CSRF Token Errors

Add to `settings.py`:
```python
CSRF_TRUSTED_ORIGINS = [
    'https://*.vercel.app',
    'https://your-custom-domain.com',
]
```

## 🎯 Quick Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] External database set up (Supabase/ElephantSQL/Railway)
- [ ] `vercel.json` created
- [ ] `api/index.py` created
- [ ] Environment variables set in Vercel dashboard
- [ ] Database migrations run
- [ ] Static files collected
- [ ] Application deployed and accessible

## 🔗 Your Live URL

After successful deployment, your application will be live at:
```
https://your-project-name.vercel.app
```

## 📞 Need Help?

- Vercel Docs: https://vercel.com/docs
- Django on Vercel: https://vercel.com/guides/deploying-django
- Check deployment logs in Vercel dashboard

---

**Note**: For the best experience with Django on Vercel, consider using **Render** or **Railway** which are better suited for Django applications. However, Vercel works fine for serverless Django deployments!
