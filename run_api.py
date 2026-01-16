#!/usr/bin/env python
"""
FastAPI Application Runner
Production-ready server startup
"""
import uvicorn
from api.core.config import settings

if __name__ == "__main__":
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.ENVIRONMENT == "development",
        log_level=settings.LOG_LEVEL.lower(),
        workers=1 if settings.ENVIRONMENT == "development" else 4,
        access_log=True
    )
