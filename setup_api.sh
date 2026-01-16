#!/bin/bash
# FastAPI Setup Script

echo "Setting up FastAPI application..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements-api.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cat > .env << EOF
# FastAPI Application Configuration

# Environment
ENVIRONMENT=development
DEBUG=True

# Database (PostgreSQL recommended for production with 2TB+ data)
DATABASE_URL=postgresql://user:password@localhost:5432/meter_db

# Database Connection Pooling (optimized for bulk operations)
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=10
DB_ECHO=False

# Security
SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(32))')
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# Pagination
DEFAULT_PAGE_SIZE=50
MAX_PAGE_SIZE=1000

# Query Optimization
QUERY_BATCH_SIZE=1000
ENABLE_QUERY_CACHING=False

# Logging
LOG_LEVEL=INFO
LOG_FILE=api.log
EOF
    echo ".env file created. Please update database credentials."
fi

# Create logs directory
mkdir -p logs

echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Update .env file with your database credentials"
echo "2. Run database migrations: cd api && alembic upgrade head"
echo "3. Start the API: python run_api.py"
