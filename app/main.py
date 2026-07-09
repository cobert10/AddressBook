
# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.logging_config import setup_logging
from app.db.database import engine, Base
from app.db import models
from app.api import address_router

setup_logging()

Base.metadata.create_all(bind=engine)

addressBookApp = FastAPI(
    title="Address Book API",
    description="API for managing addresses with geospatial search capabilities",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

addressBookApp.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

addressBookApp.include_router(address_router)

@addressBookApp.get("/", tags=["health"])
def root():
    """Health check endpoint"""
    return {
        "message": "Address Book API is running",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@addressBookApp.get("/health", tags=["health"])
def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "api_version": "1.0.0"
    }
