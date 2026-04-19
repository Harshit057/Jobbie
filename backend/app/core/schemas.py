from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    linkedin_url: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=8)


class UserResponse(UserBase):
    id: int
    current_role: Optional[str] = None
    years_of_experience: int = 0
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Resume Schemas
class ResumeBase(BaseModel):
    file_name: str
    resume_text: Optional[str] = None


class ResumeCreate(ResumeBase):
    pass


class ResumeResponse(ResumeBase):
    id: int
    file_url: Optional[str] = None
    skills: Optional[List[str]] = None
    current_role: Optional[str] = None
    years_of_experience: Optional[int] = None
    uploaded_at: datetime

    class Config:
        from_attributes = True


# Preference Schemas
class PreferenceBase(BaseModel):
    desired_roles: Optional[List[str]] = None
    desired_locations: Optional[List[str]] = None
    desired_industries: Optional[List[str]] = None
    salary_min: Optional[str] = None
    salary_max: Optional[str] = None
    currency: str = "USD"
    remote_preferred: Optional[str] = None
    work_type: Optional[str] = None
    experience_level: Optional[str] = None
    skills_to_highlight: Optional[List[str]] = None


class PreferenceCreate(PreferenceBase):
    user_id: int


class PreferenceUpdate(PreferenceBase):
    pass


class PreferenceResponse(PreferenceBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Company Schemas
class CompanyBase(BaseModel):
    name: str
    description: Optional[str] = None
    industry: Optional[str] = None
    location: Optional[str] = None
    company_size: Optional[str] = None
    website: Optional[str] = None
    linkedin_url: Optional[str] = None
    logo_url: Optional[str] = None
    founded_year: Optional[int] = None
    open_roles: Optional[List[str]] = None
    technologies: Optional[List[str]] = None


class CompanyCreate(CompanyBase):
    pass


class CompanyResponse(CompanyBase):
    id: int
    match_score: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Email Schemas
class EmailBase(BaseModel):
    subject: str
    body: str
    recipient_name: Optional[str] = None
    recipient_email: Optional[str] = None
    tone: Optional[str] = None
    email_type: Optional[str] = None


class EmailGenerateRequest(BaseModel):
    user_id: int
    company_id: int
    role: str
    recipient_name: str
    recipient_role: Optional[str] = None
    tone: str = "PROFESSIONAL"
    email_type: str = "APPLICATION"
    additional_context: Optional[str] = None


class EmailResponse(EmailBase):
    id: int
    status: str
    personalization_score: float = 0.0
    sent_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True


class EmailSendRequest(BaseModel):
    email_id: int
    recipient_email: str
    cc_emails: Optional[str] = None
    bcc_emails: Optional[str] = None


# Auth Schemas
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenData(BaseModel):
    user_id: Optional[int] = None


# Search Schemas
class CompanySearchRequest(BaseModel):
    location: Optional[str] = None
    role: Optional[str] = None
    industry: Optional[str] = None
    company_size: Optional[str] = None
    skills: Optional[List[str]] = None
    keyword: Optional[str] = None
    page: int = 0
    limit: int = 20


class CompanySearchResponse(BaseModel):
    companies: List[CompanyResponse]
    total_count: int
    page: int
    limit: int
    total_pages: int


# Generic Response Schema
class ResponseSchema(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
    timestamp: datetime
