
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.database.database import Base, engine

# Import all database models
from app.models.user import User
from app.models.business import Business
from app.models.queue import Queue
from app.models.queue_entry import QueueEntry

# Import API routers
from app.api.auth import router as auth_router
from app.api.business import router as business_router
from app.api.queue import router as queue_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="QUEVORA - Smart Queue Management Platform API",
    version="1.0.0"
)


# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register API routers
app.include_router(auth_router)
app.include_router(business_router)
app.include_router(queue_router)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to QUEVORA API",
        "application": "QUEVORA",
        "status": "online",
        "version": "1.0.0"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "database": "connected"
    }


# API information endpoint
@app.get("/api/info")
def api_info():
    return {
        "application": "QUEVORA",
        "description": "Smart Queue Management Platform",
        "version": "1.0.0",
        "modules": [
            "Authentication",
            "Business Management",
            "Queue Management"
        ],
        "status": "operational"
    }
