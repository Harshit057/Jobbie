"""
Data pipeline - Scrape and ingest data into the database.
Handles company profiles, job postings, and building embeddings.
"""

import os
import sys
import logging
from pathlib import Path
from typing import List, Dict
import json
from datetime import datetime
import sqlite3

# Add app to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.database import SessionLocal
from app.core.models import Company, JobPosting, TrainingData
from app.core.config import settings
from app.models.embedder import EmbeddingModel, DomainSpecificEmbeddings, serialize_embedding
from app.core.vector_db import VectorDatabase

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataSourceConnector:
    """Connect to various data sources to fetch companies and jobs."""
    
    @staticmethod
    def fetch_sample_companies() -> List[Dict]:
        """
        Fetch sample company data.
        In production, would connect to APIs, web scrapers, etc.
        """
        return [
            {
                "name": "TechCorp AI",
                "industry": "Artificial Intelligence",
                "size_category": "mid-market",
                "location": "San Francisco, CA",
                "description": "Leading AI company developing autonomous systems and ML solutions.",
                "specialties": ["Machine Learning", "Data Science", "Computer Vision"],
                "employee_count": 250,
                "founded_year": 2018,
                "funding_stage": "series-b",
                "website": "https://techcorp.ai"
            },
            {
                "name": "DataFlow Systems",
                "industry": "Data Analytics",
                "size_category": "scale-up",
                "location": "New York, NY",
                "description": "Cloud-based data processing and analytics platform.",
                "specialties": ["Big Data", "Cloud Computing", "Analytics"],
                "employee_count": 120,
                "founded_year": 2019,
                "funding_stage": "series-a",
                "website": "https://dataflow.io"
            },
            {
                "name": "CloudNine Infrastructure",
                "industry": "Cloud Computing",
                "size_category": "enterprise",
                "location": "Seattle, WA",
                "description": "Enterprise cloud infrastructure and DevOps solutions.",
                "specialties": ["Kubernetes", "Cloud Infrastructure", "DevOps"],
                "employee_count": 500,
                "founded_year": 2015,
                "funding_stage": "public",
                "website": "https://cloudnine.io"
            },
            {
                "name": "NeuralNet Labs",
                "industry": "Deep Learning",
                "size_category": "startup",
                "location": "Berkeley, CA",
                "description": "Research lab focused on neural architecture search and optimization.",
                "specialties": ["Deep Learning", "Research", "NAS"],
                "employee_count": 30,
                "founded_year": 2021,
                "funding_stage": "seed",
                "website": "https://neuralnet.labs"
            },
            {
                "name": "SecureData Co",
                "industry": "Cybersecurity",
                "size_category": "mid-market",
                "location": "Boston, MA",
                "description": "Data security and privacy solutions for enterprises.",
                "specialties": ["Encryption", "Privacy", "Security"],
                "employee_count": 180,
                "founded_year": 2017,
                "funding_stage": "series-b",
                "website": "https://securedata.co"
            }
        ]
    
    @staticmethod
    def fetch_sample_jobs() -> List[Dict]:
        """Fetch sample job postings."""
        return [
            {
                "company_name": "TechCorp AI",
                "title": "Senior Machine Learning Engineer",
                "description": "We're looking for a senior ML engineer to lead our computer vision team.",
                "requirements": "5+ years ML experience, strong Python, PyTorch expertise",
                "location": "San Francisco, CA",
                "salary_min": 180000,
                "salary_max": 250000,
                "required_skills": ["Python", "PyTorch", "Computer Vision", "TensorFlow"],
                "nice_to_have_skills": ["JAX", "Transformers", "CUDA"],
                "job_level": "senior",
            },
            {
                "company_name": "DataFlow Systems",
                "title": "Data Engineer",
                "description": "Join our data platform team to build scalable data pipelines.",
                "requirements": "3+ years data engineering, Spark/Hadoop, SQL",
                "location": "New York, NY",
                "salary_min": 130000,
                "salary_max": 170000,
                "required_skills": ["Apache Spark", "SQL", "Python", "Cloud Platforms"],
                "nice_to_have_skills": ["Kafka", "Flink", "DBT"],
                "job_level": "mid",
            },
            {
                "company_name": "CloudNine Infrastructure",
                "title": "DevOps Engineer",
                "description": "Build and maintain our cloud infrastructure at scale.",
                "requirements": "4+ years DevOps, Kubernetes, AWS/GCP",
                "location": "Seattle, WA",
                "salary_min": 140000,
                "salary_max": 190000,
                "required_skills": ["Kubernetes", "Docker", "AWS", "Terraform"],
                "nice_to_have_skills": ["Helm", "ArgoCD", "ELK Stack"],
                "job_level": "mid",
            },
        ]


class DataIngestionPipeline:
    """Pipeline for ingesting data and creating embeddings."""
    
    def __init__(self):
        """Initialize pipeline."""
        self.db = SessionLocal()
        self.embedder = EmbeddingModel(settings.embedding_model)
        self.domain_embedder = DomainSpecificEmbeddings(settings.embedding_model)
        self.companies_vector_db = VectorDatabase(
            name="companies",
            embedding_dim=settings.embedding_dim,
            data_dir=settings.vector_data_dir
        )
        self.jobs_vector_db = VectorDatabase(
            name="jobs",
            embedding_dim=settings.embedding_dim,
            data_dir=settings.vector_data_dir
        )

    def ingest_companies(self, companies_data: List[Dict]) -> None:
        """Ingest company data and create embeddings."""
        logger.info(f"\n📥 Ingesting {len(companies_data)} companies...")
        
        embeddings_list = []
        company_ids = []
        
        for company_data in companies_data:
            try:
                # Create company record
                company = Company(
                    name=company_data["name"],
                    industry=company_data["industry"],
                    size_category=company_data["size_category"],
                    location=company_data["location"],
                    description=company_data["description"],
                    specialties=company_data.get("specialties", []),
                    employee_count=company_data.get("employee_count"),
                    founded_year=company_data.get("founded_year"),
                    funding_stage=company_data.get("funding_stage"),
                    website=company_data.get("website"),
                    data_source="sample_data",
                    is_verified=True
                )
                
                # Create embeddings
                company_embedding = self.domain_embedder.embed_company(company_data)
                company.company_embedding = serialize_embedding(company_embedding)
                
                # Create description embedding
                if company_data.get("description"):
                    desc_embedding = self.embedder.encode_single(
                        company_data["description"][:500]
                    )
                    company.description_embedding = serialize_embedding(desc_embedding)
                
                self.db.add(company)
                self.db.flush()  # Get the company ID
                
                embeddings_list.append(company_embedding)
                company_ids.append(company.id)
                
                logger.info(f"   ✓ Ingested: {company.name}")
                
            except Exception as e:
                logger.error(f"   ✗ Error ingesting {company_data['name']}: {e}")
                self.db.rollback()
        
        # Add to vector database
        if embeddings_list:
            import numpy as np
            embeddings_array = np.array(embeddings_list)
            self.companies_vector_db.add(embeddings_array, company_ids)
            logger.info(f"✅ Added {len(company_ids)} companies to vector database")
        
        self.db.commit()

    def ingest_jobs(self, jobs_data: List[Dict]) -> None:
        """Ingest job postings and create embeddings."""
        logger.info(f"\n📥 Ingesting {len(jobs_data)} job postings...")
        
        embeddings_list = []
        job_ids = []
        
        for job_data in jobs_data:
            try:
                # Find company
                company = self.db.query(Company).filter(
                    Company.name == job_data["company_name"]
                ).first()
                
                if not company:
                    logger.warning(f"   ⚠ Company not found: {job_data['company_name']}")
                    continue
                
                job = JobPosting(
                    company_id=company.id,
                    title=job_data["title"],
                    description=job_data["description"],
                    requirements=job_data.get("requirements"),
                    location=job_data["location"],
                    salary_min=job_data.get("salary_min"),
                    salary_max=job_data.get("salary_max"),
                    required_skills=job_data.get("required_skills", []),
                    nice_to_have_skills=job_data.get("nice_to_have_skills", []),
                    job_level=job_data.get("job_level"),
                    is_active=True,
                    posted_date=datetime.utcnow()
                )
                
                # Create embedding
                job_embedding = self.domain_embedder.embed_job(job_data)
                job.job_embedding = serialize_embedding(job_embedding)
                
                self.db.add(job)
                self.db.flush()
                
                embeddings_list.append(job_embedding)
                job_ids.append(job.id)
                
                logger.info(f"   ✓ Ingested: {job.title} at {company.name}")
                
            except Exception as e:
                logger.error(f"   ✗ Error ingesting job {job_data['title']}: {e}")
                self.db.rollback()
        
        # Add to vector database
        if embeddings_list:
            import numpy as np
            embeddings_array = np.array(embeddings_list)
            self.jobs_vector_db.add(embeddings_array, job_ids)
            logger.info(f"✅ Added {len(job_ids)} jobs to vector database")
        
        self.db.commit()

    def create_training_data(self) -> None:
        """Create synthetic training pairs for model fine-tuning."""
        logger.info("\n🎯 Creating training data pairs...")
        
        companies = self.db.query(Company).all()
        jobs = self.db.query(JobPosting).all()
        
        training_pairs = []
        
        # Create positive pairs (relevant company-job pairs)
        for job in jobs:
            company = self.db.query(Company).filter(Company.id == job.company_id).first()
            
            if company:
                pair = TrainingData(
                    query_text=f"{job.title} at {job.location}",
                    company_id=company.id,
                    relevance_label=0.9,  # High relevance
                    is_positive=True,
                    source="synthetic",
                    data_split="train"
                )
                training_pairs.append(pair)
        
        # Create negative pairs (less relevant)
        import random
        for i, job in enumerate(jobs[:3]):  # Sample some jobs
            for company in random.sample(companies, min(2, len(companies))):
                if company.id != job.company_id:  # Different company
                    pair = TrainingData(
                        query_text=f"{job.title}",
                        company_id=company.id,
                        relevance_label=0.3,  # Low relevance
                        is_positive=False,
                        source="synthetic",
                        data_split="train"
                    )
                    training_pairs.append(pair)
        
        # Add all pairs
        for pair in training_pairs:
            self.db.add(pair)
        
        self.db.commit()
        logger.info(f"✅ Created {len(training_pairs)} training pairs")

    def close(self):
        """Close database connection."""
        self.db.close()


def main():
    """Main data ingestion function."""
    logger.info("=" * 60)
    logger.info("📊 Data Ingestion Pipeline")
    logger.info("=" * 60)
    
    try:
        # Initialize pipeline
        pipeline = DataIngestionPipeline()
        
        # Get sample data
        companies_data = DataSourceConnector.fetch_sample_companies()
        jobs_data = DataSourceConnector.fetch_sample_jobs()
        
        # Ingest data
        pipeline.ingest_companies(companies_data)
        pipeline.ingest_jobs(jobs_data)
        
        # Create training data
        pipeline.create_training_data()
        
        pipeline.close()
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ Data ingestion complete!")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.error("\n" + "=" * 60)
        logger.error(f"❌ Data ingestion failed: {e}")
        logger.error("=" * 60)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
