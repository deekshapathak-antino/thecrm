@echo off
REM FastAPI Setup Script for Windows

echo Setting up FastAPI application...

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements-api.txt

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo Creating .env file from template...
    (
        echo # FastAPI Application Configuration
        echo.
        echo # Environment
        echo ENVIRONMENT=development
        echo DEBUG=True
        echo.
        echo # Database (PostgreSQL recommended for production with 2TB+ data)
        echo DATABASE_URL=postgresql://user:password@localhost:5432/meter_db
        echo.
        echo # Database Connection Pooling (optimized for bulk operations)
        echo DB_POOL_SIZE=20
        echo DB_MAX_OVERFLOW=10
        echo DB_ECHO=False
        echo.
        echo # Security
        echo SECRET_KEY=change-this-secret-key-in-production-use-long-random-string
        echo ACCESS_TOKEN_EXPIRE_MINUTES=30
        echo.
        echo # CORS
        echo CORS_ORIGINS=http://localhost:3000,http://localhost:8000
        echo.
        echo # Pagination
        echo DEFAULT_PAGE_SIZE=50
        echo MAX_PAGE_SIZE=1000
        echo.
        echo # Query Optimization
        echo QUERY_BATCH_SIZE=1000
        echo ENABLE_QUERY_CACHING=False
        echo.
        echo # Logging
        echo LOG_LEVEL=INFO
        echo LOG_FILE=api.log
    ) > .env
    echo .env file created. Please update database credentials.
)

REM Create logs directory
if not exist "logs" mkdir logs

echo Setup complete!
echo.
echo Next steps:
echo 1. Update .env file with your database credentials
echo 2. Run database migrations: cd api ^&^& alembic upgrade head
echo 3. Start the API: python run_api.py

pause
