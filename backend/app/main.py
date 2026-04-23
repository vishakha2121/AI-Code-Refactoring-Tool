from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
import os
from dotenv import load_dotenv

load_dotenv()

from app.routers import upload, refactor, tests, security, cicd
from app.config import settings

app = FastAPI(
    title="AI Code Refactoring Tool",
    description="Convert legacy code to modern architecture with AI",
    version="1.0.0"
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(upload.router, prefix="/api", tags=["Upload"])
app.include_router(refactor.router, prefix="/api", tags=["Refactor"])
app.include_router(tests.router, prefix="/api", tags=["Tests"])
app.include_router(security.router, prefix="/api", tags=["Security"])
app.include_router(cicd.router, prefix="/api", tags=["CI/CD"])

@app.get("/")
async def root():
    return {"message": "AI Code Refactoring Tool API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}