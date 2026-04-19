"""
Embedding models - Create and manage vector representations.
Handles fine-tuning and inference for all embedding tasks.
"""

import os
import numpy as np
import pickle
from typing import List, Tuple, Union
from pathlib import Path
import logging

from sentence_transformers import SentenceTransformer, util
import torch

logger = logging.getLogger(__name__)


class EmbeddingModel:
    """
    Wrapper for sentence-transformers embedding models.
    Provides consistent interface for encoding text to vectors.
    """

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2",
        device: str = None,
        model_dir: str = "./models/embeddings"
    ):
        """
        Initialize embedding model.
        
        Args:
            model_name: HuggingFace model identifier
            device: 'cuda' or 'cpu' (auto-detect if None)
            model_dir: Directory to cache models
        """
        self.model_name = model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model_dir = Path(model_dir)
        self.model_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Loading embedding model: {model_name} on {self.device}")
        
        # Load model
        cache_folder = self.model_dir / model_name.replace("/", "-")
        self.model = SentenceTransformer(
            model_name,
            cache_folder=str(cache_folder),
            device=self.device
        )
        self.embedding_dim = self.model.get_sentence_embedding_dimension()
        
        logger.info(f"Embedding dimension: {self.embedding_dim}")

    def encode(
        self,
        texts: Union[str, List[str]],
        batch_size: int = 32,
        normalize: bool = True,
        show_progress: bool = False
    ) -> np.ndarray:
        """
        Encode text(s) to embeddings.
        
        Args:
            texts: Single text or list of texts
            batch_size: Batch size for encoding
            normalize: Normalize vectors to unit length
            show_progress: Show progress bar
            
        Returns:
            numpy array of shape (n_texts, embedding_dim)
        """
        if isinstance(texts, str):
            texts = [texts]
        
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            normalize_embeddings=normalize,
            show_progress_bar=show_progress
        )
        
        return np.array(embeddings)

    def encode_single(self, text: str, normalize: bool = True) -> np.ndarray:
        """Encode a single text."""
        return self.encode(text, batch_size=1, normalize=normalize)[0]

    def similarity(
        self,
        text1: Union[str, np.ndarray],
        text2: Union[str, np.ndarray]
    ) -> float:
        """
        Calculate cosine similarity between two texts/vectors.
        
        Returns:
            Similarity score between 0 and 1
        """
        if isinstance(text1, str):
            emb1 = self.encode_single(text1)
        else:
            emb1 = text1
            
        if isinstance(text2, str):
            emb2 = self.encode_single(text2)
        else:
            emb2 = text2
        
        # Cosine similarity
        return float(np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2)))

    def batch_similarity(
        self,
        query: Union[str, np.ndarray],
        candidates: Union[List[str], np.ndarray],
        top_k: int = None
    ) -> List[Tuple[int, float]]:
        """
        Calculate similarity between query and multiple candidates.
        
        Returns:
            List of (index, similarity) tuples, sorted by similarity desc
        """
        if isinstance(query, str):
            query_emb = self.encode_single(query)
        else:
            query_emb = query
        
        if isinstance(candidates[0], str) if candidates else False:
            candidate_embs = self.encode(candidates)
        else:
            candidate_embs = np.array(candidates)
        
        # Calculate similarities
        similarities = np.dot(candidate_embs, query_emb) / (
            np.linalg.norm(candidate_embs, axis=1) * np.linalg.norm(query_emb)
        )
        
        # Sort by similarity descending
        indices = np.argsort(similarities)[::-1]
        results = [(int(idx), float(similarities[idx])) for idx in indices]
        
        if top_k:
            results = results[:top_k]
        
        return results

    def save_model(self, path: str):
        """Save model to disk."""
        self.model.save(path)
        logger.info(f"Model saved to {path}")

    def load_model(self, path: str):
        """Load model from disk."""
        self.model = SentenceTransformer(path, device=self.device)
        logger.info(f"Model loaded from {path}")


class DomainSpecificEmbeddings:
    """
    Create domain-specific embeddings by combining base embeddings with
    specialized components for job/company domain.
    """

    def __init__(self, base_model_name: str = "all-MiniLM-L6-v2"):
        """Initialize with base embedding model."""
        self.base_embedder = EmbeddingModel(base_model_name)
        self.embedding_dim = self.base_embedder.embedding_dim

    def embed_user_profile(self, user_data: dict) -> np.ndarray:
        """
        Create embedding for user profile combining multiple signals.
        
        Args:
            user_data: Dict with keys like 'resume', 'industries', 'roles', 'locations'
            
        Returns:
            Combined embedding vector
        """
        embeddings = []
        weights = []
        
        # Resume text (25% weight)
        if user_data.get("resume"):
            resume_emb = self.base_embedder.encode_single(user_data["resume"][:500])
            embeddings.append(resume_emb)
            weights.append(0.25)
        
        # Industries (20% weight)
        if user_data.get("industries"):
            industry_text = " ".join(user_data["industries"])
            industry_emb = self.base_embedder.encode_single(industry_text)
            embeddings.append(industry_emb)
            weights.append(0.20)
        
        # Job roles (20% weight)
        if user_data.get("roles"):
            roles_text = " ".join(user_data["roles"])
            roles_emb = self.base_embedder.encode_single(roles_text)
            embeddings.append(roles_emb)
            weights.append(0.20)
        
        # Locations (15% weight)
        if user_data.get("locations"):
            location_text = " ".join(user_data["locations"])
            location_emb = self.base_embedder.encode_single(location_text)
            embeddings.append(location_emb)
            weights.append(0.15)
        
        # Experience level (20% weight)
        if user_data.get("experience_level"):
            exp_emb = self.base_embedder.encode_single(user_data["experience_level"])
            embeddings.append(exp_emb)
            weights.append(0.20)
        
        # Weighted combination
        if not embeddings:
            return np.zeros(self.embedding_dim)
        
        combined = np.average(
            embeddings,
            axis=0,
            weights=weights[:len(embeddings)]
        )
        
        # Normalize
        combined = combined / np.linalg.norm(combined)
        return combined

    def embed_company(self, company_data: dict) -> np.ndarray:
        """
        Create embedding for company combining multiple signals.
        
        Args:
            company_data: Dict with company info
            
        Returns:
            Combined embedding vector
        """
        embeddings = []
        weights = []
        
        # Company name and description (30% weight)
        if company_data.get("description"):
            desc_emb = self.base_embedder.encode_single(company_data["description"][:500])
            embeddings.append(desc_emb)
            weights.append(0.30)
        
        # Industries and specialties (25% weight)
        if company_data.get("specialties"):
            spec_text = " ".join(company_data["specialties"][:10])
            spec_emb = self.base_embedder.encode_single(spec_text)
            embeddings.append(spec_emb)
            weights.append(0.25)
        
        # Industry (20% weight)
        if company_data.get("industry"):
            industry_emb = self.base_embedder.encode_single(company_data["industry"])
            embeddings.append(industry_emb)
            weights.append(0.20)
        
        # Company size and funding stage (15% weight)
        company_profile = f"{company_data.get('size_category', '')} {company_data.get('funding_stage', '')}"
        if company_profile.strip():
            profile_emb = self.base_embedder.encode_single(company_profile)
            embeddings.append(profile_emb)
            weights.append(0.15)
        
        # Location (10% weight)
        if company_data.get("location"):
            loc_emb = self.base_embedder.encode_single(company_data["location"])
            embeddings.append(loc_emb)
            weights.append(0.10)
        
        if not embeddings:
            return np.zeros(self.embedding_dim)
        
        combined = np.average(
            embeddings,
            axis=0,
            weights=weights[:len(embeddings)]
        )
        
        combined = combined / np.linalg.norm(combined)
        return combined

    def embed_job(self, job_data: dict) -> np.ndarray:
        """Embed job posting combining title, description, and skills."""
        embeddings = []
        weights = []
        
        # Job description (40% weight)
        if job_data.get("description"):
            desc_emb = self.base_embedder.encode_single(job_data["description"][:500])
            embeddings.append(desc_emb)
            weights.append(0.40)
        
        # Required skills (25% weight)
        if job_data.get("required_skills"):
            skills_text = " ".join(job_data["required_skills"][:20])
            skills_emb = self.base_embedder.encode_single(skills_text)
            embeddings.append(skills_emb)
            weights.append(0.25)
        
        # Technologies (20% weight)
        if job_data.get("technologies"):
            tech_text = " ".join(job_data["technologies"][:10])
            tech_emb = self.base_embedder.encode_single(tech_text)
            embeddings.append(tech_emb)
            weights.append(0.20)
        
        # Job title (15% weight)
        if job_data.get("title"):
            title_emb = self.base_embedder.encode_single(job_data["title"])
            embeddings.append(title_emb)
            weights.append(0.15)
        
        if not embeddings:
            return np.zeros(self.embedding_dim)
        
        combined = np.average(
            embeddings,
            axis=0,
            weights=weights[:len(embeddings)]
        )
        
        combined = combined / np.linalg.norm(combined)
        return combined


def serialize_embedding(embedding: np.ndarray) -> bytes:
    """Serialize embedding vector to bytes for storage."""
    return pickle.dumps(embedding)


def deserialize_embedding(data: bytes) -> np.ndarray:
    """Deserialize embedding vector from bytes."""
    return pickle.loads(data)
