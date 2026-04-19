"""
RAG Retriever - Retrieve relevant documents from vector database.
Handles semantic search and ranking of results.
"""

import logging
import numpy as np
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class RetrievalResult:
    """Result from retrieval."""
    object_id: str
    similarity_score: float
    rank: int
    metadata: Dict = None


class RAGRetriever:
    """
    Retriever for RAG pipeline.
    Searches vector database for relevant documents.
    """

    def __init__(
        self,
        vector_db,
        embedder,
        top_k: int = 10,
        similarity_threshold: float = 0.3
    ):
        """
        Initialize retriever.
        
        Args:
            vector_db: VectorDatabase instance
            embedder: EmbeddingModel instance
            top_k: Number of results to return
            similarity_threshold: Minimum similarity score
        """
        self.vector_db = vector_db
        self.embedder = embedder
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold

    def retrieve_by_text(
        self,
        query_text: str,
        top_k: Optional[int] = None,
        filters: Dict = None
    ) -> List[RetrievalResult]:
        """
        Retrieve relevant documents by text query.
        
        Args:
            query_text: User query
            top_k: Override default top_k
            filters: Additional filters (not implemented yet)
            
        Returns:
            List of RetrievalResult objects
        """
        top_k = top_k or self.top_k
        
        # Embed query
        query_embedding = self.embedder.encode_single(query_text)
        
        # Search vector database
        results = self.vector_db.search(
            query_embedding,
            k=top_k,
            threshold=self.similarity_threshold
        )
        
        # Convert to RetrievalResult objects
        retrieval_results = [
            RetrievalResult(
                object_id=obj_id,
                similarity_score=similarity,
                rank=i,
                metadata=self.vector_db.get_metadata(obj_id)
            )
            for i, (obj_id, similarity) in enumerate(results)
        ]
        
        return retrieval_results

    def retrieve_by_embedding(
        self,
        embedding: np.ndarray,
        top_k: Optional[int] = None
    ) -> List[RetrievalResult]:
        """Retrieve using pre-computed embedding."""
        top_k = top_k or self.top_k
        
        results = self.vector_db.search(
            embedding,
            k=top_k,
            threshold=self.similarity_threshold
        )
        
        retrieval_results = [
            RetrievalResult(
                object_id=obj_id,
                similarity_score=similarity,
                rank=i,
                metadata=self.vector_db.get_metadata(obj_id)
            )
            for i, (obj_id, similarity) in enumerate(results)
        ]
        
        return retrieval_results

    def retrieve_similar_companies(
        self,
        company_id: str,
        exclude_id: bool = True,
        top_k: Optional[int] = None
    ) -> List[RetrievalResult]:
        """
        Find companies similar to a given company.
        (Requires embedding lookup from DB)
        """
        top_k = top_k or self.top_k
        # This would need access to database to get company embedding
        # Implementation depends on actual DB setup
        pass

    def retrieve_for_user(
        self,
        user_profile_embedding: np.ndarray,
        top_k: Optional[int] = None
    ) -> List[RetrievalResult]:
        """
        Retrieve most relevant companies for a user based on their profile.
        
        Args:
            user_profile_embedding: User's combined profile embedding
            top_k: Number of results
            
        Returns:
            List of relevant companies
        """
        top_k = top_k or self.top_k
        
        results = self.vector_db.search(
            user_profile_embedding,
            k=top_k,
            threshold=self.similarity_threshold
        )
        
        retrieval_results = [
            RetrievalResult(
                object_id=obj_id,
                similarity_score=similarity,
                rank=i,
                metadata=self.vector_db.get_metadata(obj_id)
            )
            for i, (obj_id, similarity) in enumerate(results)
        ]
        
        return retrieval_results


class MultiIndexRetriever:
    """
    Retriever that searches across multiple indices.
    Combines results from companies, jobs, and other indices.
    """

    def __init__(
        self,
        vector_db_manager,
        embedder,
        top_k_per_index: int = 5
    ):
        """
        Initialize multi-index retriever.
        
        Args:
            vector_db_manager: VectorDatabaseManager instance
            embedder: EmbeddingModel instance
            top_k_per_index: Results per index
        """
        self.vector_db_manager = vector_db_manager
        self.embedder = embedder
        self.top_k_per_index = top_k_per_index

    def retrieve(
        self,
        query_text: str,
        indices: List[str],
        weights: Dict[str, float] = None
    ) -> Dict[str, List[RetrievalResult]]:
        """
        Retrieve from multiple indices.
        
        Args:
            query_text: Query text
            indices: List of index names to search
            weights: Relative importance of each index
            
        Returns:
            Dict mapping index name -> list of results
        """
        query_embedding = self.embedder.encode_single(query_text)
        
        results = {}
        for index_name in indices:
            try:
                vector_db = self.vector_db_manager.get(index_name)
                retriever = RAGRetriever(
                    vector_db,
                    self.embedder,
                    top_k=self.top_k_per_index
                )
                
                index_results = retriever.retrieve_by_embedding(query_embedding)
                results[index_name] = index_results
                
            except ValueError as e:
                logger.warning(f"Index '{index_name}' not found: {e}")
        
        return results

    def retrieve_combined(
        self,
        query_text: str,
        indices: List[str],
        top_k_total: int = 10
    ) -> List[Tuple[str, RetrievalResult]]:
        """
        Retrieve and combine results from multiple indices.
        
        Returns:
            List of (index_name, result) tuples
        """
        results_by_index = self.retrieve(query_text, indices)
        
        # Flatten and combine
        combined = []
        for index_name, results in results_by_index.items():
            for result in results:
                combined.append((index_name, result))
        
        # Sort by similarity score
        combined.sort(key=lambda x: x[1].similarity_score, reverse=True)
        
        return combined[:top_k_total]
