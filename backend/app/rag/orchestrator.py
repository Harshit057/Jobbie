"""
RAG Orchestrator - Main orchestration for the RAG pipeline.
Coordinates retrieval, reranking, and generation.
"""

import logging
from typing import Dict, List, Optional
from dataclasses import dataclass
import numpy as np

logger = logging.getLogger(__name__)


@dataclass
class RAGOutput:
    """Output from RAG pipeline."""
    company_id: str
    company_name: str
    company_context: Dict
    generated_email: Dict
    retrieval_score: float
    reranking_score: float
    overall_confidence: float


class RAGOrchestrator:
    """
    Main orchestrator for Retrieval-Augmented Generation.
    Combines retriever, reranker, and generator.
    """

    def __init__(
        self,
        retriever,
        reranker,
        generator,
        db_session=None
    ):
        """
        Initialize orchestrator.
        
        Args:
            retriever: RAGRetriever instance
            reranker: Reranker instance (Simple or ML)
            generator: EmailGenerator instance
            db_session: Database session for fetching data
        """
        self.retriever = retriever
        self.reranker = reranker
        self.generator = generator
        self.db = db_session
        
        logger.info("RAG Orchestrator initialized")

    def generate_outreach(
        self,
        user_id: str,
        top_k: int = 5,
        include_job_context: bool = True
    ) -> List[RAGOutput]:
        """
        Generate personalized outreach emails for a user.
        
        Args:
            user_id: User ID
            top_k: Number of companies to generate emails for
            include_job_context: Include job postings in context
            
        Returns:
            List of RAGOutput with generated emails
        """
        results = []
        
        # 1. Get user profile and embedding
        user_data = self._get_user_data(user_id)
        if not user_data:
            logger.error(f"User {user_id} not found")
            return results
        
        user_embedding = self._get_user_embedding(user_data)
        
        # 2. Retrieve relevant companies
        logger.info(f"Retrieving companies for user {user_id}...")
        retrieved = self.retriever.retrieve_for_user(
            user_embedding,
            top_k=top_k * 2  # Get more to rerank
        )
        
        if not retrieved:
            logger.warning(f"No companies retrieved for user {user_id}")
            return results
        
        # 3. Fetch full company data
        companies_data = self._fetch_company_data(
            [r.object_id for r in retrieved],
            include_jobs=include_job_context
        )
        
        # 4. Rerank companies
        logger.info(f"Reranking {len(companies_data)} companies...")
        reranked = self.reranker.rerank(
            companies_data,
            user_data,
            user_embedding
        )
        
        # 5. Generate emails for top companies
        for company_data, rerank_score in reranked[:top_k]:
            try:
                # Get retrieval score
                retrieval_score = next(
                    (r.similarity_score for r in retrieved
                     if r.object_id == company_data.get('id')),
                    0.0
                )
                
                # Generate email
                email = self.generator.generate_email(
                    recipient_name=self._get_recipient_name(company_data),
                    company_name=company_data.get('name', ''),
                    company_context=company_data,
                    user_context=user_data,
                    style='professional'
                )
                
                # Combine confidence scores
                overall_confidence = (
                    retrieval_score * 0.3 +
                    rerank_score * 0.4 +
                    email.get('quality_score', 0.5) * 0.3
                )
                
                # Create output
                output = RAGOutput(
                    company_id=company_data.get('id'),
                    company_name=company_data.get('name'),
                    company_context=self._sanitize_context(company_data),
                    generated_email=email,
                    retrieval_score=float(retrieval_score),
                    reranking_score=float(rerank_score),
                    overall_confidence=float(overall_confidence)
                )
                
                results.append(output)
                logger.info(f"Generated email for {company_data.get('name')} "
                           f"(confidence: {overall_confidence:.2f})")
                
            except Exception as e:
                logger.error(f"Error generating email for {company_data.get('name')}: {e}")
                continue
        
        return results

    def generate_single_email(
        self,
        user_id: str,
        company_id: str
    ) -> Optional[RAGOutput]:
        """
        Generate email for a specific company.
        
        Args:
            user_id: User ID
            company_id: Target company ID
            
        Returns:
            RAGOutput or None if generation fails
        """
        # Get user and company data
        user_data = self._get_user_data(user_id)
        company_data = self._get_company_data(company_id)
        
        if not user_data or not company_data:
            return None
        
        # Get embeddings
        user_embedding = self._get_user_embedding(user_data)
        company_embedding = self._get_company_embedding(company_data)
        
        # Calculate similarity
        similarity = self._calculate_similarity(user_embedding, company_embedding)
        
        # Rerank
        rerank_score = self.reranker.rerank(
            [company_data],
            user_data,
            user_embedding
        )[0][1]
        
        # Generate email
        email = self.generator.generate_email(
            recipient_name=self._get_recipient_name(company_data),
            company_name=company_data.get('name', ''),
            company_context=company_data,
            user_context=user_data
        )
        
        overall_confidence = (
            similarity * 0.3 + rerank_score * 0.4 + email.get('quality_score', 0.5) * 0.3
        )
        
        return RAGOutput(
            company_id=company_data.get('id'),
            company_name=company_data.get('name'),
            company_context=self._sanitize_context(company_data),
            generated_email=email,
            retrieval_score=float(similarity),
            reranking_score=float(rerank_score),
            overall_confidence=float(overall_confidence)
        )

    def improve_with_feedback(
        self,
        generation_id: str,
        user_feedback: Dict
    ) -> None:
        """
        Improve RAG system based on user feedback.
        
        Args:
            generation_id: ID of generation that received feedback
            user_feedback: Feedback dict with 'rating', 'edited_subject', 'edited_body'
        """
        logger.info(f"Recording feedback for generation {generation_id}")
        
        # Store feedback for model training
        if hasattr(self, '_store_feedback'):
            self._store_feedback(generation_id, user_feedback)
        
        # Could trigger retraining if enough feedback accumulated
        if hasattr(self, '_check_retrain_threshold'):
            self._check_retrain_threshold()

    # ---- Helper methods ----

    def _get_user_data(self, user_id: str) -> Optional[Dict]:
        """Fetch user profile data from database."""
        # Implementation depends on your DB setup
        # For now, placeholder
        return {
            'id': user_id,
            'full_name': 'User Name',
            'preferred_industries': [],
            'preferred_roles': [],
            'preferred_locations': [],
            'company_size_preference': 'mid-market'
        }

    def _get_user_embedding(self, user_data: Dict) -> np.ndarray:
        """Get user profile embedding."""
        from models.embedder import DomainSpecificEmbeddings
        embedder = DomainSpecificEmbeddings()
        return embedder.embed_user_profile(user_data)

    def _get_company_data(self, company_id: str) -> Optional[Dict]:
        """Fetch company data from database."""
        # Placeholder
        return None

    def _get_company_embedding(self, company_data: Dict) -> np.ndarray:
        """Get company embedding."""
        from models.embedder import DomainSpecificEmbeddings
        embedder = DomainSpecificEmbeddings()
        return embedder.embed_company(company_data)

    def _fetch_company_data(
        self,
        company_ids: List[str],
        include_jobs: bool = True
    ) -> List[Dict]:
        """Fetch full company data with job postings."""
        # Placeholder for database fetch
        return []

    def _get_recipient_name(self, company_data: Dict) -> str:
        """Extract recipient name from company data."""
        return company_data.get('primary_contact_name', 'there')

    def _calculate_similarity(
        self,
        emb1: np.ndarray,
        emb2: np.ndarray
    ) -> float:
        """Calculate cosine similarity between embeddings."""
        if emb1 is None or emb2 is None:
            return 0.5
        
        return float(
            np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        )

    def _sanitize_context(self, company_data: Dict) -> Dict:
        """Remove sensitive fields from company context."""
        sensitive_fields = ['internal_notes', 'employee_emails', 'phone']
        
        sanitized = {k: v for k, v in company_data.items()
                    if k not in sensitive_fields}
        return sanitized


class BatchRAGOrchestrator:
    """Handle batch generation for multiple users."""

    def __init__(self, orchestrator: RAGOrchestrator):
        """Initialize with main orchestrator."""
        self.orchestrator = orchestrator

    def generate_batch(
        self,
        user_ids: List[str],
        top_k: int = 5
    ) -> Dict[str, List[RAGOutput]]:
        """
        Generate emails for multiple users.
        
        Returns:
            Dict mapping user_id -> list of RAGOutput
        """
        results = {}
        
        for user_id in user_ids:
            try:
                user_results = self.orchestrator.generate_outreach(
                    user_id=user_id,
                    top_k=top_k
                )
                results[user_id] = user_results
                logger.info(f"Generated {len(user_results)} emails for user {user_id}")
            except Exception as e:
                logger.error(f"Error processing user {user_id}: {e}")
                results[user_id] = []
        
        return results
