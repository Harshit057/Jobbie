from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Email(Base):
    __tablename__ = "emails"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    recipient_email = Column(String(255))
    recipient_name = Column(String(255))
    subject = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    tone = Column(String(50))  # PROFESSIONAL, CASUAL, FORMAL
    email_type = Column(String(50))  # APPLICATION, INQUIRY, NETWORKING
    status = Column(String(50), default="DRAFT")  # DRAFT, SENT, OPENED, CLICKED
    personalization_score = Column(Float, default=0.0)  # 0-100
    sent_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="emails")
    company = relationship("Company", back_populates="emails")
    activities = relationship("EmailActivity", back_populates="email", cascade="all, delete-orphan")
