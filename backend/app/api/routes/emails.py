from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.models import Email, EmailActivity, Company
from app.core.schemas import EmailGenerateRequest, EmailResponse, EmailSendRequest
from app.core.jwt import get_current_user
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/emails", tags=["emails"])


@router.post("/generate", response_model=EmailResponse, status_code=201)
def generate_email(
    email_data: EmailGenerateRequest,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Generate a personalized email for a company"""
    if email_data.user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to generate email for this user"
        )
    
    # Verify company exists
    company = db.query(Company).filter(Company.id == email_data.company_id).first()
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    
    # TODO: Call OpenAI API to generate email
    # For now, generate a basic template
    subject = f"Application for {email_data.role} position at {company.name}"
    body = f"""Dear {email_data.recipient_name},

I am writing to express my strong interest in the {email_data.role} position at {company.name}.

With my experience and skills, I believe I can make a valuable contribution to your team. {email_data.additional_context or ''}

I would appreciate the opportunity to discuss how my background aligns with your company's needs.

Best regards"""
    
    # Create email record
    db_email = Email(
        user_id=email_data.user_id,
        company_id=email_data.company_id,
        recipient_name=email_data.recipient_name,
        recipient_email=None,  # Will be set when sending
        subject=subject,
        body=body,
        tone=email_data.tone,
        email_type=email_data.email_type,
        status="DRAFT",
        personalization_score=0.75  # Default score
    )
    
    db.add(db_email)
    db.commit()
    db.refresh(db_email)
    
    return db_email


@router.post("/send", response_model=EmailResponse)
def send_email(
    send_data: EmailSendRequest,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Send an email"""
    email = db.query(Email).filter(Email.id == send_data.email_id).first()
    if not email:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Email not found"
        )
    
    if email.user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to send this email"
        )
    
    # TODO: Actually send email using SendGrid/Mailgun/AWS SES
    # For now, just update the status
    email.recipient_email = send_data.recipient_email
    email.status = "SENT"
    email.sent_at = datetime.utcnow()
    
    db.commit()
    db.refresh(email)
    
    # Create activity record
    activity = EmailActivity(
        email_id=email.id,
        activity_type="SENT"
    )
    db.add(activity)
    db.commit()
    
    return email


@router.get("/{email_id}", response_model=EmailResponse)
def get_email(
    email_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Get an email by ID"""
    email = db.query(Email).filter(Email.id == email_id).first()
    if not email:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Email not found"
        )
    
    if email.user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this email"
        )
    
    return email


@router.put("/{email_id}", response_model=EmailResponse)
def update_email(
    email_id: int,
    email_update: dict,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Update an email (only if not sent)"""
    email = db.query(Email).filter(Email.id == email_id).first()
    if not email:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Email not found"
        )
    
    if email.user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this email"
        )
    
    if email.status != "DRAFT":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Can only update draft emails"
        )
    
    for field, value in email_update.items():
        if value is not None and hasattr(email, field):
            setattr(email, field, value)
    
    db.commit()
    db.refresh(email)
    return email
