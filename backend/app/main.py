"""
Main FastAPI application entry point.
Initializes routes, middleware, RAG pipelines, and core services.
"""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from datetime import datetime

from app.core.config import settings
from app.core.database import init_db

# Setup logging
logging.basicConfig(
    level=settings.log_level,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered job outreach engine with custom RAG pipeline",
    debug=settings.debug
)


# ---- Middleware ----

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:4200",  # Angular
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gzip compression
app.add_middleware(GZipMiddleware, minimum_size=1000)


# ---- Startup/Shutdown Events ----

@app.on_event("startup")
async def startup_event():
    """Initialize on startup."""
    logger.info("=" * 60)
    logger.info("🚀 Starting Jobbie AI Backend")
    logger.info("=" * 60)
    
    # Initialize database
    try:
        init_db()
        logger.info("✅ Database initialized")
    except Exception as e:
        logger.warning(f"⚠️ Database initialization: {e}")
    
    # Log configuration
    logger.info(f"🔧 Environment: {settings.environment}")
    logger.info(f"📊 Embedding Model: {settings.embedding_model}")
    logger.info(f"🤖 Generator Model: {settings.generator_model}")
    logger.info(f"🧠 Reranker Type: {settings.reranker_type}")
    logger.info(f"📦 Vector DB: {settings.vector_db_type}")
    
    logger.info("=" * 60)


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    logger.info("🛑 Shutting down Jobbie AI Backend...")


# ---- Health & Status Endpoints ----

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Jobbie AI Backend",
        "version": settings.app_version,
        "docs": "/docs",
        "api": "/api/v1"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "app": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment
    }


@app.get("/api/v1/status")
async def status():
    """API status endpoint."""
    return {
        "status": "operational",
        "timestamp": datetime.utcnow().isoformat(),
        "services": {
            "api": "operational",
            "database": "operational",
            "embeddings": "operational",
            "rag_pipeline": "operational",
            "vector_database": "operational"
        },
        "models": {
            "embeddings": settings.embedding_model,
            "generation": settings.generator_model,
            "reranking": settings.reranker_type
        }
    }


# ---- API Routes (to be implemented) ----

# Future route structure:
# from app.api import auth, search, rag, emails, companies
# 
# app.include_router(auth.router, prefix="/api/v1", tags=["auth"])
# app.include_router(search.router, prefix="/api/v1", tags=["search"])  
# app.include_router(rag.router, prefix="/api/v1", tags=["rag"])
# app.include_router(emails.router, prefix="/api/v1", tags=["emails"])
# app.include_router(companies.router, prefix="/api/v1", tags=["companies"])


# ---- Error Handlers ----

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return {
        "error": "Internal server error",
        "message": str(exc) if settings.debug else "An error occurred"
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )


@app.get("/api/health")
def api_health_check():
    """API health check endpoint"""
    return health_check()


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Jobbie API",
        "service": settings.app_name,
        "version": settings.app_version,
        "docs": "/docs",
        "health": "/health"
    }


# Custom error handlers
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error",
            "data": None,
            "timestamp": datetime.utcnow().isoformat()
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
