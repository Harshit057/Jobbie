"""RAG pipeline routes."""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.jwt import get_current_user
from app.core.models import User, Company, Email
from app.rag.orchestrator import RAGOrchestrator
from app.models.embedder import EmbeddingModel, DomainSpecificEmbeddings
from app.core.vector_db import VectorDatabaseManager
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/rag", tags=["rag"])


# Request/Response schemas
class RAGGenerateRequest(BaseModel):
    """Request to generate emails via RAG pipeline."""
    company_ids: List[int]
    tone: str = "PROFESSIONAL"
    include_context: Optional[str] = None


class RAGOutput(BaseModel):
    """RAG generation output."""
    company_id: int
    company_name: str
    subject: str
    body: str
    quality_score: float
    confidence: float
    reasoning: Optional[str] = None


class RAGGenerateResponse(BaseModel):
    """Response from RAG generation."""
    emails: List[RAGOutput]
    total_generated: int
    average_quality: float


class FeedbackRequest(BaseModel):
    """User feedback on generated email."""
    email_id: int
    rating: int  # 1-5
    helpful: bool
    improvements: Optional[str] = None


@router.post("/generate", response_model=RAGGenerateResponse)
async def generate_emails_rag(
    request: RAGGenerateRequest,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Generate emails for multiple companies using RAG pipeline.
    
    Args:
        request: Companies to generate emails for
        db: Database session
        current_user_id: Current authenticated user
        
    Returns:
        RAGGenerateResponse with generated emails
        
    Raises:
        HTTPException: If user not found or companies invalid
    """
    # Get user
    user = db.query(User).filter(User.id == current_user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Initialize RAG components
    try:
        embedder = EmbeddingModel()
        domain_embeddings = DomainSpecificEmbeddings(embedder)
        vector_db = VectorDatabaseManager()
        orchestrator = RAGOrchestrator(
            embedder=embedder,
            domain_embeddings=domain_embeddings,
            vector_db=vector_db,
            db=db
        )
    except Exception as e:
        logger.error(f"Failed to initialize RAG pipeline: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to initialize RAG pipeline"
        )
    
    # Validate companies exist
    companies = db.query(Company).filter(
        Company.id.in_(request.company_ids)
    ).all()
    
    if len(companies) != len(request.company_ids):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="One or more companies not found"
        )
    
    # Generate emails
    generated_emails = []
    total_quality = 0.0
    
    try:
        for company in companies:
            # Use RAG orchestrator to generate email
            result = orchestrator.generate_single_email(
                company=company,
                user=user,
                tone=request.tone,
                include_context=request.include_context
            )
            
            # Create Email record
            email = Email(
                user_id=user.id,
                company_id=company.id,
                subject=result['subject'],
                body=result['body'],
                tone=request.tone,
                status="DRAFT"
            )
            db.add(email)
            db.flush()  # Get ID without committing
            
            generated_emails.append(RAGOutput(
                company_id=company.id,
                company_name=company.name,
                subject=result['subject'],
                body=result['body'],
                quality_score=result.get('quality_score', 0.5),
                confidence=result.get('confidence', 0.5),
                reasoning=result.get('reasoning', None)
            ))
            
            total_quality += result.get('quality_score', 0.5)
        
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"Error generating emails: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate emails"
        )
    
    # Calculate average quality
    avg_quality = total_quality / len(generated_emails) if generated_emails else 0.0
    
    return RAGGenerateResponse(
        emails=generated_emails,
        total_generated=len(generated_emails),
        average_quality=avg_quality
    )


@router.post("/search")
async def search_rag(
    query: str,
    top_k: int = 10,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Search companies using RAG semantic search.
    
    Args:
        query: Search query
        top_k: Number of results to return
        db: Database session
        current_user_id: Current authenticated user
        
    Returns:
        List of matching companies with scores
    """
    try:
        embedder = EmbeddingModel()
        vector_db = VectorDatabaseManager()
        
        # Encode query
        query_embedding = embedder.encode(query)[0]
        
        # Search in company index
        results = vector_db.get_index("companies").search(
            query_embedding,
            k=top_k
        )
        
        # Get company details
        company_results = []
        for result in results:
            company = db.query(Company).filter(
                Company.id == result['object_id']
            ).first()
            
            if company:
                company_results.append({
                    "id": company.id,
                    "name": company.name,
                    "description": company.description,
                    "industry": company.industry,
                    "location": company.location,
                    "similarity_score": float(result['similarity_score']),
                    "website": company.website
                })
        
        return {
            "query": query,
            "total_results": len(company_results),
            "companies": company_results
        }
    
    except Exception as e:
        logger.error(f"Search failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Search failed"
        )


@router.post("/feedback")
async def provide_feedback(
    feedback: FeedbackRequest,
    db: Session = Depends(get_db),
    current_user_id: int = Depends(get_current_user)
):
    """Provide feedback on generated email for model improvement.
    
    Args:
        feedback: User feedback on email
        db: Database session
        current_user_id: Current authenticated user
        
    Returns:
        Confirmation of feedback storage
    """
    try:
        email = db.query(Email).filter(Email.id == feedback.email_id).first()
        if not email:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Email not found"
            )
        
        if email.user_id != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to provide feedback on this email"
            )
        
        # Store feedback (could be used for model retraining)
        email.feedback_score = feedback.rating
        email.feedback_helpful = feedback.helpful
        email.feedback_notes = feedback.improvements
        
        db.commit()
        
        return {
            "status": "success",
            "message": "Feedback stored successfully",
            "email_id": feedback.email_id
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error storing feedback: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to store feedback"
        )
