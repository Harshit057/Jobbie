from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.models import Preference, User
from app.core.schemas import PreferenceCreate, PreferenceUpdate, PreferenceResponse
from app.core.jwt import get_current_user
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/preferences", tags=["preferences"])


@router.post("", response_model=PreferenceResponse, status_code=201)
def create_preference(
    preference_data: PreferenceUpdate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Create or update job preferences for the current user"""
    # Check if preference already exists
    existing_pref = db.query(Preference).filter(Preference.user_id == current_user_id).first()
    
    if existing_pref:
        # Update existing preference
        for field, value in preference_data.dict(exclude_unset=True).items():
            setattr(existing_pref, field, value)
        db.commit()
        db.refresh(existing_pref)
        return existing_pref
    else:
        # Create new preference
        db_preference = Preference(
            user_id=current_user_id,
            **preference_data.dict()
        )
        db.add(db_preference)
        db.commit()
        db.refresh(db_preference)
        return db_preference


@router.get("/{user_id}", response_model=PreferenceResponse)
def get_preferences(
    user_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Get job preferences for a user"""
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this user's preferences"
        )
    
    preference = db.query(Preference).filter(Preference.user_id == user_id).first()
    if not preference:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Preferences not found"
        )
    return preference


@router.put("/{user_id}", response_model=PreferenceResponse)
def update_preferences(
    user_id: int,
    preference_data: PreferenceUpdate,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Update job preferences for a user"""
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this user's preferences"
        )
    
    preference = db.query(Preference).filter(Preference.user_id == user_id).first()
    if not preference:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Preferences not found"
        )
    
    for field, value in preference_data.dict(exclude_unset=True).items():
        setattr(preference, field, value)
    
    db.commit()
    db.refresh(preference)
    return preference
