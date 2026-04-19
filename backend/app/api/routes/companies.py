from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from app.core.database import get_db
from app.core.models import Company, CompanyMatch
from app.core.schemas import CompanyResponse, CompanySearchRequest
from app.core.jwt import get_current_user
import logging
from typing import List

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/companies", tags=["companies"])


@router.post("/search", status_code=200)
def search_companies(
    search_params: CompanySearchRequest,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Search for companies with filters"""
    query = db.query(Company)
    
    # Apply filters
    if search_params.location:
        query = query.filter(Company.location.ilike(f"%{search_params.location}%"))
    
    if search_params.industry:
        query = query.filter(Company.industry.ilike(f"%{search_params.industry}%"))
    
    if search_params.company_size:
        query = query.filter(Company.company_size == search_params.company_size)
    
    if search_params.keyword:
        query = query.filter(
            or_(
                Company.name.ilike(f"%{search_params.keyword}%"),
                Company.description.ilike(f"%{search_params.keyword}%")
            )
        )
    
    # Get total count before pagination
    total_count = query.count()
    
    # Apply pagination
    offset = search_params.page * search_params.limit
    companies = query.offset(offset).limit(search_params.limit).all()
    
    # Calculate match scores for each company
    companies_with_scores = []
    for company in companies:
        match = db.query(CompanyMatch).filter(
            and_(CompanyMatch.user_id == current_user_id, CompanyMatch.company_id == company.id)
        ).first()
        
        company_dict = {
            "id": company.id,
            "name": company.name,
            "description": company.description,
            "industry": company.industry,
            "location": company.location,
            "company_size": company.company_size,
            "website": company.website,
            "linkedin_url": company.linkedin_url,
            "logo_url": company.logo_url,
            "founded_year": company.founded_year,
            "open_roles": company.open_roles,
            "technologies": company.technologies,
            "created_at": company.created_at,
            "updated_at": company.updated_at,
            "match_score": match.match_score if match else 0
        }
        companies_with_scores.append(company_dict)
    
    total_pages = (total_count + search_params.limit - 1) // search_params.limit
    
    return {
        "companies": companies_with_scores,
        "total_count": total_count,
        "page": search_params.page,
        "limit": search_params.limit,
        "total_pages": total_pages
    }


@router.get("", status_code=200)
def get_companies(
    location: str = Query(None),
    role: str = Query(None),
    industry: str = Query(None),
    company_size: str = Query(None),
    page: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Get companies with optional filters (GET endpoint)"""
    query = db.query(Company)
    
    if location:
        query = query.filter(Company.location.ilike(f"%{location}%"))
    
    if industry:
        query = query.filter(Company.industry.ilike(f"%{industry}%"))
    
    if company_size:
        query = query.filter(Company.company_size == company_size)
    
    if role:
        query = query.filter(Company.open_roles.ilike(f"%{role}%"))
    
    total_count = query.count()
    
    offset = page * limit
    companies = query.offset(offset).limit(limit).all()
    
    companies_with_scores = []
    for company in companies:
        match = db.query(CompanyMatch).filter(
            and_(CompanyMatch.user_id == current_user_id, CompanyMatch.company_id == company.id)
        ).first()
        
        company_dict = {
            "id": company.id,
            "name": company.name,
            "description": company.description,
            "industry": company.industry,
            "location": company.location,
            "company_size": company.company_size,
            "website": company.website,
            "linkedin_url": company.linkedin_url,
            "logo_url": company.logo_url,
            "founded_year": company.founded_year,
            "open_roles": company.open_roles,
            "technologies": company.technologies,
            "created_at": company.created_at,
            "updated_at": company.updated_at,
            "match_score": match.match_score if match else 0
        }
        companies_with_scores.append(company_dict)
    
    total_pages = (total_count + limit - 1) // limit
    
    return {
        "companies": companies_with_scores,
        "total_count": total_count,
        "page": page,
        "limit": limit,
        "total_pages": total_pages
    }


@router.get("/{company_id}", response_model=CompanyResponse)
def get_company(
    company_id: int,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Get a specific company by ID"""
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    
    match = db.query(CompanyMatch).filter(
        and_(CompanyMatch.user_id == current_user_id, CompanyMatch.company_id == company.id)
    ).first()
    
    return {
        **company.__dict__,
        "match_score": match.match_score if match else 0
    }
