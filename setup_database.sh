#!/bin/bash
# Database Setup Script for CRM HRMS Portal

echo "=========================================="
echo "CRM HRMS Portal - Database Setup"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv_new" ]; then
    echo "❌ Virtual environment not found. Creating..."
    python3 -m venv venv_new
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv_new/bin/activate

# Install dependencies
echo "✅ Installing dependencies..."
pip install -r requirements.txt
pip install psycopg2-binary dj-database-url

# Check database type
echo ""
echo "Select database type:"
echo "1) SQLite (Default - Development)"
echo "2) PostgreSQL (Production)"
read -p "Enter choice (1 or 2): " db_choice

if [ "$db_choice" == "2" ]; then
    echo ""
    echo "PostgreSQL Setup:"
    read -p "Database name [crm_db]: " db_name
    db_name=${db_name:-crm_db}
    
    read -p "Database user [crm_user]: " db_user
    db_user=${db_user:-crm_user}
    
    read -p "Database password: " db_password
    
    read -p "Database host [localhost]: " db_host
    db_host=${db_host:-localhost}
    
    read -p "Database port [5432]: " db_port
    db_port=${db_port:-5432}
    
    # Create .env file
    echo "Creating .env file..."
    cat > .env << EOF
SECRET_KEY=$(python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgresql://${db_user}:${db_password}@${db_host}:${db_port}/${db_name}
EOF
    
    echo "✅ .env file created with PostgreSQL configuration"
    echo ""
    echo "⚠️  Make sure PostgreSQL is installed and database/user are created!"
    echo "   Run these commands in PostgreSQL:"
    echo "   CREATE DATABASE ${db_name};"
    echo "   CREATE USER ${db_user} WITH PASSWORD '${db_password}';"
    echo "   GRANT ALL PRIVILEGES ON DATABASE ${db_name} TO ${db_user};"
else
    echo ""
    echo "✅ Using SQLite (default database)"
    echo "   Database file: db.sqlite3"
fi

# Run migrations
echo ""
echo "✅ Running database migrations..."
python manage.py migrate

# Collect static files
echo ""
echo "✅ Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "=========================================="
echo "✅ Database setup complete!"
echo "=========================================="
echo ""
echo "To start the server:"
echo "  source venv_new/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "To create admin user:"
echo "  python manage.py createsuperuser"
echo ""
