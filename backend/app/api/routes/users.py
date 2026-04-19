from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.models import User, Resume
from app.core.schemas import UserResponse, ResumeResponse
from app.core.jwt import get_current_user
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Get user by ID (only owner or admin can access)"""
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this user"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.post("/resume", response_model=ResumeResponse)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Upload user resume"""
    # Verify user exists
    user = db.query(User).filter(User.id == current_user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # TODO: Handle file upload to storage (S3, etc.)
    # For now, just store the file reference
    
    resume_text = ""
    try:
        content = await file.read()
        # TODO: Parse resume content (PDF, DOCX, etc.)
        resume_text = content.decode('utf-8', errors='ignore')
    except Exception as e:
        logger.error(f"Error reading resume file: {str(e)}")
    
    # Create resume record
    db_resume = Resume(
        user_id=current_user_id,
        file_name=file.filename,
        file_path=f"uploads/resume/{current_user_id}/{file.filename}",
        resume_text=resume_text
    )
    
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    
    return db_resume


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_update: dict,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Update user information"""
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this user"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    for field, value in user_update.items():
        if value is not None and hasattr(user, field):
            setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user
