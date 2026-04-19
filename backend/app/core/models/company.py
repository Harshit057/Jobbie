from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text)
    industry = Column(String(255), index=True)
    location = Column(String(255), index=True)
    company_size = Column(String(50))  # STARTUP, SMALL, MEDIUM, LARGE, ENTERPRISE
    website = Column(String(255))
    linkedin_url = Column(String(255))
    logo_url = Column(String(255))
    founded_year = Column(Integer)
    open_roles = Column(Text)  # JSON array or comma-separated
    technologies = Column(Text)  # JSON array or comma-separated
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    matches = relationship("CompanyMatch", back_populates="company", cascade="all, delete-orphan")
    emails = relationship("Email", back_populates="company", cascade="all, delete-orphan")
