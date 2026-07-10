from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Database
from app.database.base import Base
from app.database.session import engine

# Models
from app.models import HCP, Interaction

# API Router
from app.api.router import api_router

# Create database tables
Base.metadata.create_all(bind=engine)

# FastAPI App
app = FastAPI(
    title="AI CRM HCP Backend",
    description="AI-powered CRM for Healthcare Professionals using FastAPI, PostgreSQL, LangGraph, and Groq",
    version="1.0.0",
)

# ==========================
# CORS Configuration
# ==========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(api_router)

# Root Endpoint
@app.get("/")
def root():
    return {
        "message": "AI CRM HCP Backend is Running 🚀",
        "version": "1.0.0",
        "status": "Running",
    }

# Health Check Endpoint
@app.get("/health")
def health():
    return {
        "status": "OK",
        "database": "Connected",
        "service": "AI CRM HCP Backend",
    }