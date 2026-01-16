#!/bin/bash
# Helper script to prepare and deploy to Vercel

echo "=========================================="
echo "Vercel Deployment Preparation"
echo "=========================================="
echo ""

# Check if we're in the right directory
if [ ! -f "manage.py" ]; then
    echo "❌ Error: manage.py not found. Run this script from the project root."
    exit 1
fi

# Activate virtual environment
if [ -d "venv_new" ]; then
    echo "✅ Activating virtual environment..."
    source venv_new/bin/activate
else
    echo "⚠️  Virtual environment not found. Creating..."
    python3 -m venv venv_new
    source venv_new/bin/activate
    pip install -r requirements.txt
fi

# Check if vercel.json exists
if [ ! -f "vercel.json" ]; then
    echo "❌ Error: vercel.json not found!"
    exit 1
fi

# Check if api/index.py exists
if [ ! -f "api/index.py" ]; then
    echo "❌ Error: api/index.py not found!"
    exit 1
fi

echo "✅ Configuration files found"
echo ""

# Collect static files
echo "📦 Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "=========================================="
echo "✅ Project is ready for Vercel deployment!"
echo "=========================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Push code to GitHub:"
echo "   git add ."
echo "   git commit -m 'Ready for Vercel deployment'"
echo "   git push origin main"
echo ""
echo "2. Set up external database (required):"
echo "   - Go to https://supabase.com (recommended)"
echo "   - Create a free PostgreSQL database"
echo "   - Copy the connection string"
echo ""
echo "3. Deploy to Vercel:"
echo "   - Go to https://vercel.com"
echo "   - Import your GitHub repository"
echo "   - Set environment variables:"
echo "     * SECRET_KEY (generate with: python -c \"from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())\")"
echo "     * DEBUG=False"
echo "     * ALLOWED_HOSTS=*.vercel.app"
echo "     * DATABASE_URL=postgresql://..."
echo ""
echo "4. After deployment, run migrations:"
echo "   vercel env pull .env.local"
echo "   python manage.py migrate"
echo ""
echo "📖 See VERCEL_DEPLOYMENT.md for detailed instructions"
echo ""
