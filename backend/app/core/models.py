"""
SQLAlchemy models for the application database.
Defines all tables and relationships.
"""

from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Float, Boolean, DateTime,
    ForeignKey, JSON, LargeBinary, Enum, Index, Table
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
import uuid

Base = declarative_base()


class User(Base):
    """User account with authentication and profile information."""
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    full_name = Column(String)
    resume_text = Column(Text)
    resume_filename = Column(String)
    
    # Profile data
    preferred_industries = Column(JSON, default=list)  # List of industries
    preferred_roles = Column(JSON, default=list)  # List of job titles
    preferred_locations = Column(JSON, default=list)  # List of locations
    salary_min = Column(Integer)
    salary_max = Column(Integer)
    experience_level = Column(String)  # entry, mid, senior, lead
    
    # Preferences
    resume_embedding = Column(LargeBinary)  # Pickled embedding vector
    preferences_embedding = Column(LargeBinary)  # Pickled embedding vector
    
    # Settings
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relationships
    emails_sent = relationship("EmailRecord", back_populates="user", cascade="all, delete-orphan")
    company_interactions = relationship("CompanyInteraction", back_populates="user", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index('idx_user_email', 'email'),
        Index('idx_user_created_at', 'created_at'),
    )


class Company(Base):
    """Company data and profiles."""
    __tablename__ = "companies"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False, index=True)
    industry = Column(String, index=True)
    size_category = Column(String)  # startup, scale-up, mid-market, enterprise
    location = Column(String)
    website = Column(String)
    description = Column(Text)
    
    # Company data
    employee_count = Column(Integer)
    founded_year = Column(Integer)
    funding_stage = Column(String)  # pre-seed, seed, series-a, series-b, etc.
    specialties = Column(JSON, default=list)  # List of specialties/technologies
    
    # Embeddings
    company_embedding = Column(LargeBinary)  # Pickled embedding vector
    description_embedding = Column(LargeBinary)
    
    # Metadata
    relevance_score = Column(Float, default=0.0)  # For user relevance
    data_source = Column(String)  # Where data came from
    is_verified = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    job_postings = relationship("JobPosting", back_populates="company", cascade="all, delete-orphan")
    interactions = relationship("CompanyInteraction", back_populates="company", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index('idx_company_name', 'name'),
        Index('idx_company_industry', 'industry'),
        Index('idx_company_location', 'location'),
    )


class JobPosting(Base):
    """Job postings from companies."""
    __tablename__ = "job_postings"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    
    title = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=False)
    requirements = Column(Text)
    salary_min = Column(Integer)
    salary_max = Column(Integer)
    salary_currency = Column(String, default="USD")
    
    job_level = Column(String)  # entry, mid, senior
    employment_type = Column(String)  # full-time, part-time, contract
    location = Column(String, index=True)
    remote_friendly = Column(Boolean, default=False)
    
    # Keywords and skills
    required_skills = Column(JSON, default=list)
    nice_to_have_skills = Column(JSON, default=list)
    technologies = Column(JSON, default=list)
    
    # Embeddings
    job_embedding = Column(LargeBinary)  # Pickled embedding
    
    # Metadata
    url = Column(String)
    source = Column(String)  # Where it came from (LinkedIn, company site, etc.)
    posted_date = Column(DateTime)
    application_deadline = Column(DateTime)
    is_active = Column(Boolean, default=True, index=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="job_postings")
    
    __table_args__ = (
        Index('idx_job_company_id', 'company_id'),
        Index('idx_job_title', 'title'),
        Index('idx_job_location', 'location'),
    )


class EmailRecord(Base):
    """Sent and tracked emails."""
    __tablename__ = "email_records"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    
    recipient_email = Column(String, nullable=False, index=True)
    recipient_name = Column(String)
    subject = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    
    # Personalization data
    personalization_tokens = Column(JSON, default=dict)  # Used tokens in email
    company_context = Column(JSON)  # Retrieved context for generation
    
    # Generation metadata
    model_used = Column(String)  # Which model generated this
    generation_score = Column(Float)  # Quality score of generation
    
    # Tracking
    status = Column(String, default="draft")  # draft, sent, opened, clicked, replied, bounced
    sent_at = Column(DateTime)
    opened_at = Column(DateTime)
    replied_at = Column(DateTime)
    
    # Analytics
    open_count = Column(Integer, default=0)
    click_count = Column(Integer, default=0)
    reply_text = Column(Text)
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="emails_sent")
    
    __table_args__ = (
        Index('idx_email_user_id', 'user_id'),
        Index('idx_email_company_id', 'company_id'),
        Index('idx_email_status', 'status'),
        Index('idx_email_sent_at', 'sent_at'),
    )


class CompanyInteraction(Base):
    """Track user interactions with companies."""
    __tablename__ = "company_interactions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    
    interaction_type = Column(String)  # view, email_sent, email_opened, reply_received, rejected
    relevance_score = Column(Float)  # How relevant for this user (0-1)
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="company_interactions")
    company = relationship("Company", back_populates="interactions")
    
    __table_args__ = (
        Index('idx_interaction_user_company', 'user_id', 'company_id'),
        Index('idx_interaction_type', 'interaction_type'),
    )


class TrainingData(Base):
    """Labeled training data for model fine-tuning."""
    __tablename__ = "training_data"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    
    # Input
    query_text = Column(Text, nullable=False)  # User query or context
    query_embedding = Column(LargeBinary)
    
    # Target
    company_id = Column(String, ForeignKey("companies.id"))
    job_id = Column(String, ForeignKey("job_postings.id"))
    
    # Labels
    relevance_label = Column(Float)  # 0-1 score
    quality_label = Column(Float)  # 0-1 email quality
    is_positive = Column(Boolean)  # Binary relevance
    
    # Source
    source = Column(String)  # manual, feedback, synthetic, public
    annotator_id = Column(String)  # Who created this
    
    # Metadata
    data_split = Column(String)  # train, val, test
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_training_data_split', 'data_split'),
        Index('idx_training_data_source', 'source'),
    )


class ModelMetadata(Base):
    """Store metadata about trained models."""
    __tablename__ = "model_metadata"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    
    model_name = Column(String, nullable=False, index=True)
    model_type = Column(String)  # embedding, ranking, generator, etc.
    model_version = Column(String)  # v1.0, v1.1, etc.
    
    # Model info
    base_model = Column(String)  # Base model used (e.g., all-MiniLM-L6-v2)
    framework = Column(String)  # PyTorch, HuggingFace, etc.
    
    # Training info
    training_date = Column(DateTime)
    training_duration_seconds = Column(Integer)
    training_samples = Column(Integer)
    
    # Metrics
    metrics = Column(JSON)  # Dict of evaluation metrics
    
    # File paths
    model_path = Column(String)  # Where model is stored
    config_path = Column(String)
    
    # Status
    is_active = Column(Boolean, default=True, index=True)
    is_production = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_model_name', 'model_name'),
        Index('idx_model_is_production', 'is_production'),
    )


class VectorIndex(Base):
    """Track vector indices and their metadata."""
    __tablename__ = "vector_indices"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    
    index_name = Column(String, unique=True, nullable=False, index=True)
    index_type = Column(String)  # faiss, chroma, etc.
    data_type = Column(String)  # company, job, email, user, etc.
    
    # Index info
    vector_dimension = Column(Integer)
    total_vectors = Column(Integer, default=0)
    embedding_model = Column(String)  # Which model created embeddings
    
    # File paths
    index_path = Column(String)
    metadata_path = Column(String)
    
    # Status
    is_active = Column(Boolean, default=True)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_vector_index_active', 'is_active'),
    )


class SystemMetrics(Base):
    """Track system performance and usage metrics."""
    __tablename__ = "system_metrics"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    
    metric_type = Column(String, index=True)  # model_inference, email_sent, api_latency, etc.
    metric_name = Column(String)
    
    value = Column(Float, nullable=False)
    tags = Column(JSON, default=dict)  # Additional metadata
    
    recorded_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    __table_args__ = (
        Index('idx_metrics_type_time', 'metric_type', 'recorded_at'),
    )
