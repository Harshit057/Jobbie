"""
Initialize database - create tables and seed initial data.
Run this once to set up the database schema.
"""

import os
import sys
import logging
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.database import init_db, SessionLocal
from app.core.models import Base, ModelMetadata, VectorIndex
from app.core.config import settings
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_database():
    """Create all database tables."""
    logger.info("🔧 Initializing database...")
    logger.info(f"   Database URL: {settings.database_url}")
    
    try:
        init_db()
        logger.info("✅ Database tables created successfully")
    except Exception as e:
        logger.error(f"❌ Failed to create database: {e}")
        raise


def seed_initial_data():
    """Seed database with initial data."""
    logger.info("\n📝 Seeding initial data...")
    
    db = SessionLocal()
    try:
        # Check if already seeded
        if db.query(ModelMetadata).first():
            logger.info("   Database already seeded, skipping...")
            return
        
        # Add default models metadata
        default_models = [
            ModelMetadata(
                model_name="sentence-transformers-default",
                model_type="embedding",
                model_version="v1.0",
                base_model=settings.embedding_model,
                framework="sentence-transformers",
                training_date=datetime.utcnow(),
                model_path=f"{settings.models_dir}/embeddings/default",
                is_active=True,
                is_production=True,
                metrics={"dimensions": settings.embedding_dim}
            ),
            ModelMetadata(
                model_name="email-generator-template",
                model_type="generator",
                model_version="v1.0",
                base_model="template-based",
                framework="custom",
                training_date=datetime.utcnow(),
                model_path=f"{settings.models_dir}/generator/template",
                is_active=True,
                is_production=True,
                metrics={"type": "rule-based"}
            ),
        ]
        
        for model in default_models:
            db.add(model)
            logger.info(f"   Added model: {model.model_name}")
        
        # Add default vector indices
        default_indices = [
            VectorIndex(
                index_name="companies",
                index_type="faiss",
                data_type="company",
                vector_dimension=settings.embedding_dim,
                embedding_model=settings.embedding_model,
                index_path=f"{settings.vector_data_dir}/companies.index",
                metadata_path=f"{settings.vector_data_dir}/companies_metadata.pkl",
                is_active=True
            ),
            VectorIndex(
                index_name="jobs",
                index_type="faiss",
                data_type="job",
                vector_dimension=settings.embedding_dim,
                embedding_model=settings.embedding_model,
                index_path=f"{settings.vector_data_dir}/jobs.index",
                metadata_path=f"{settings.vector_data_dir}/jobs_metadata.pkl",
                is_active=True
            ),
            VectorIndex(
                index_name="users",
                index_type="faiss",
                data_type="user",
                vector_dimension=settings.embedding_dim,
                embedding_model=settings.embedding_model,
                index_path=f"{settings.vector_data_dir}/users.index",
                metadata_path=f"{settings.vector_data_dir}/users_metadata.pkl",
                is_active=True
            ),
        ]
        
        for index in default_indices:
            db.add(index)
            logger.info(f"   Added vector index: {index.index_name}")
        
        db.commit()
        logger.info("✅ Initial data seeded successfully")
        
    except Exception as e:
        logger.error(f"❌ Failed to seed data: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def main():
    """Main initialization function."""
    logger.info("=" * 60)
    logger.info("🚀 Jobbie Backend Database Initialization")
    logger.info("=" * 60)
    
    try:
        init_database()
        seed_initial_data()
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ Database initialization complete!")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.error("\n" + "=" * 60)
        logger.error("❌ Initialization failed!")
        logger.error("=" * 60)
        sys.exit(1)


if __name__ == "__main__":
    main()
