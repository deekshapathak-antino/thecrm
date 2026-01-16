# FastAPI Quick Start Guide

## Production-Level Consumer Meter Installation QC1 API

This guide will help you set up and run the FastAPI application for handling bulk Consumer Meter Installation data (up to 2TB).

## Prerequisites

- Python 3.9+
- PostgreSQL (recommended for production) or SQLite (for development)
- pip

## Quick Setup

### 1. Install Dependencies

```bash
# Windows
setup_api.bat

# Linux/Mac
chmod +x setup_api.sh
./setup_api.sh

# Or manually:
pip install -r requirements-api.txt
```

### 2. Configure Environment

Edit `.env` file with your database credentials:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/meter_db
SECRET_KEY=your-secret-key-here
```

### 3. Set Up Database

```bash
cd api

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 4. Run the API

```bash
# Development mode
python run_api.py

# Or with uvicorn directly
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

## API Usage

### Authentication

All endpoints require Bearer token authentication:

```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:8000/v1/inventory/cons-mi-qc1
```

### Example Request

```bash
curl -X GET "http://localhost:8000/v1/inventory/cons-mi-qc1?page=1&limit=50&discom=ABC&qclStatus=PASS" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Query Parameters

- `fromDate`: Filter by installationDate (YYYY-MM-DD)
- `toDate`: Filter by installationDate (YYYY-MM-DD)
- `discom`: Filter by Discom
- `circle`: Filter by Circle
- `division`: Filter by Division
- `qclStatus`: PASS / FAIL / PENDING
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 50, max: 1000)

## Memory Management Features

✅ **Connection Pooling**: Configurable pool size (default: 20 connections)
✅ **Indexed Queries**: All filter columns are indexed
✅ **Pagination**: Server-side pagination prevents loading all records
✅ **Efficient COUNT**: Uses COUNT(*) instead of loading records
✅ **Query Optimization**: Batch processing and result streaming

## Production Deployment

1. Set `ENVIRONMENT=production` in `.env`
2. Use PostgreSQL with proper indexing
3. Configure connection pooling based on your load
4. Set up monitoring and logging
5. Use reverse proxy (nginx) with SSL
6. Configure rate limiting

## Next Steps

- Add remaining 30-40 APIs following the same pattern
- Implement caching layer (Redis) for frequently accessed data
- Add async database operations for better concurrency
- Implement data export to CSV functionality

## Support

For issues or questions, check the main README at `api/README.md`
