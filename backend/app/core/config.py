"""
Application configuration and settings.
Load from environment variables with sensible defaults.
"""

import os
from pydantic_settings import BaseSettings
from typing import Optional, List


class Settings(BaseSettings):
    """Application settings"""
    
    # ---- Environment ----
    environment: str = os.getenv("ENVIRONMENT", "development")
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # ---- Database ----
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: int = int(os.getenv("DB_PORT", "5432"))
    db_name: str = os.getenv("DB_NAME", "jobbie")
    db_user: str = os.getenv("DB_USER", "postgres")
    db_password: str = os.getenv("DB_PASSWORD", "password")
    database_url: str = os.getenv(
        "DATABASE_URL",
        f"postgresql://{os.getenv('DB_USER', 'postgres')}:{os.getenv('DB_PASSWORD', 'password')}"
        f"@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}/{os.getenv('DB_NAME', 'jobbie')}"
    )
    sql_echo: bool = os.getenv("SQL_ECHO", "False").lower() == "true"
    
    # ---- Redis ----
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # ---- JWT ----
    jwt_secret_key: str = os.getenv(
        "JWT_SECRET_KEY",
        "your-super-secret-jwt-key-at-least-32-characters-long-for-development-only"
    )
    jwt_algorithm: str = "HS256"
    jwt_expiration_hours: int = 24
    
    # ---- API ----
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    api_prefix: str = "/api/v1"
    
    # ---- App Info ----
    app_name: str = "Jobbie AI Backend"
    app_version: str = "1.0.0"
    
    # ---- ML Models ----
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    embedding_dim: int = int(os.getenv("EMBEDDING_DIM", "384"))
    embedding_batch_size: int = int(os.getenv("EMBEDDING_BATCH_SIZE", "32"))
    
    generator_model: str = os.getenv("GENERATOR_MODEL", "distilgpt2")
    generator_temperature: float = float(os.getenv("GENERATOR_TEMPERATURE", "0.7"))
    generator_max_length: int = int(os.getenv("GENERATOR_MAX_LENGTH", "256"))
    
    reranker_type: str = os.getenv("RERANKER_TYPE", "simple")  # simple, ml, hybrid
    
    # ---- Vector Database ----
    vector_db_type: str = os.getenv("VECTOR_DB_TYPE", "faiss")
    vector_index_type: str = os.getenv("VECTOR_INDEX_TYPE", "flat")  # flat, ivf, hnsw
    vector_data_dir: str = os.getenv("VECTOR_DATA_DIR", "./data/vectors")
    
    # ---- Model Paths ----
    models_dir: str = os.getenv("MODELS_DIR", "./models")
    data_dir: str = os.getenv("DATA_DIR", "./data")
    logs_dir: str = os.getenv("LOGS_DIR", "./logs")
    
    # ---- RAG Configuration ----
    rag_top_k: int = int(os.getenv("RAG_TOP_K", "10"))
    rag_retrieval_threshold: float = float(os.getenv("RAG_RETRIEVAL_THRESHOLD", "0.3"))
    rag_batch_size: int = int(os.getenv("RAG_BATCH_SIZE", "32"))
    
    # ---- Training ----
    training_data_split: dict = {
        "train": 0.7,
        "val": 0.15,
        "test": 0.15
    }
    training_batch_size: int = int(os.getenv("TRAINING_BATCH_SIZE", "32"))
    training_learning_rate: float = float(os.getenv("TRAINING_LR", "2e-5"))
    training_epochs: int = int(os.getenv("TRAINING_EPOCHS", "3"))
    
    # ---- Async Workers ----
    celery_broker_url: str = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/1")
    celery_result_backend: str = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/2")
    worker_concurrency: int = int(os.getenv("WORKER_CONCURRENCY", "4"))
    
    # ---- Data Sources ----
    scraper_enabled: bool = os.getenv("SCRAPER_ENABLED", "False").lower() == "true"
    scraper_batch_size: int = int(os.getenv("SCRAPER_BATCH_SIZE", "50"))
    
    # ---- Feature Flags ----
    use_ml_reranker: bool = os.getenv("USE_ML_RERANKER", "False").lower() == "true"
    use_fine_tuned_generator: bool = os.getenv("USE_FINE_TUNED_GENERATOR", "False").lower() == "true"
    enable_feedback_collection: bool = os.getenv("ENABLE_FEEDBACK_COLLECTION", "True").lower() == "true"
    enable_auto_retraining: bool = os.getenv("ENABLE_AUTO_RETRAINING", "False").lower() == "true"
    
    # ---- Limits ----
    max_emails_per_day: int = int(os.getenv("MAX_EMAILS_PER_DAY", "100"))
    max_generations_per_request: int = int(os.getenv("MAX_GENERATIONS_PER_REQUEST", "20"))
    
    # ---- Logging ----
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Create settings instance
settings = Settings()

# Create necessary directories
import pathlib
for dir_path in [settings.models_dir, settings.data_dir, settings.logs_dir, settings.vector_data_dir]:
    pathlib.Path(dir_path).mkdir(parents=True, exist_ok=True)
