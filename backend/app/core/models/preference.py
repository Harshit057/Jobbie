from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, ARRAY
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Preference(Base):
    __tablename__ = "preferences"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    desired_roles = Column(Text)  # JSON array or comma-separated
    desired_locations = Column(Text)
    desired_industries = Column(Text)
    salary_min = Column(String(50))
    salary_max = Column(String(50))
    currency = Column(String(3), default="USD")
    remote_preferred = Column(String(50))  # REMOTE, HYBRID, ON_SITE
    work_type = Column(String(50))  # FULL_TIME, PART_TIME, CONTRACT, INTERNSHIP
    experience_level = Column(String(50))
    skills_to_highlight = Column(Text)  # JSON array or comma-separated
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="preference")
