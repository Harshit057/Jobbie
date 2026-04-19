"""
RAG Reranker - Rerank retrieved results using machine learning.
Improves precision by scoring relevance more accurately.
"""

import logging
import numpy as np
from typing import List, Dict, Tuple
import pickle

logger = logging.getLogger(__name__)


class SimpleReranker:
    """
    Simple reranker using heuristics and scoring functions.
    Can be upgraded to ML-based ranking later.
    """

    def __init__(self):
        """Initialize reranker."""
        self.feature_weights = {
            'embeddings_similarity': 0.4,
            'text_overlap': 0.2,
            'relevance_score': 0.2,
            'freshness': 0.1,
            'interaction_history': 0.1
        }

    def score_company(
        self,
        company: Dict,
        user_profile: Dict,
        user_embedding: np.ndarray,
        company_embedding: np.ndarray,
        initial_similarity: float
    ) -> float:
        """
        Score a company for relevance to a user.
        
        Returns:
            Relevance score (0-1)
        """
        scores = {}
        
        # Embedding similarity (40% weight)
        scores['embeddings_similarity'] = initial_similarity
        
        # Industry match (20% weight)
        industry_match = 0.0
        if user_profile.get('preferred_industries') and company.get('industry'):
            if company['industry'] in user_profile['preferred_industries']:
                industry_match = 1.0
            else:
                # Partial match with similar industries
                industry_match = 0.5
        scores['text_overlap'] = industry_match
        
        # Company size preference (20% weight)
        size_score = 0.5  # Default
        user_size_pref = user_profile.get('company_size_preference')
        company_size = company.get('size_category')
        
        if user_size_pref and company_size:
            if user_size_pref == company_size:
                size_score = 1.0
            elif user_size_pref == 'flexible':
                size_score = 0.8
            else:
                size_score = 0.3
        
        scores['relevance_score'] = size_score
        
        # Location match (10% weight)
        location_match = 0.5
        if user_profile.get('preferred_locations') and company.get('location'):
            if company['location'] in user_profile['preferred_locations']:
                location_match = 1.0
            elif company.get('remote_friendly'):
                location_match = 0.9
            else:
                location_match = 0.3
        
        scores['freshness'] = location_match
        
        # Interaction history (10% weight)
        interaction_score = 0.5
        if company.get('user_interactions_count'):
            # Prefer less contacted companies
            interaction_score = max(0.2, 1.0 - (company['user_interactions_count'] * 0.1))
        
        scores['interaction_history'] = interaction_score
        
        # Combine scores with weights
        total_score = sum(
            scores[key] * weight
            for key, weight in self.feature_weights.items()
        )
        
        return min(1.0, max(0.0, total_score))

    def rerank_results(
        self,
        results: List[Dict],
        user_profile: Dict,
        user_embedding: np.ndarray,
        embeddings_map: Dict = None
    ) -> List[Tuple[Dict, float]]:
        """
        Rerank retrieved results.
        
        Args:
            results: Retrieved items
            user_profile: User profile data
            user_embedding: User's embedding vector
            embeddings_map: Map of item_id -> embedding
            
        Returns:
            List of (item, score) tuples sorted by score
        """
        scored_results = []
        
        for result in results:
            # Get item embedding
            item_embedding = None
            if embeddings_map:
                item_embedding = embeddings_map.get(result.get('id'))
            
            # Calculate similarity if embedding available
            initial_similarity = 0.5
            if user_embedding is not None and item_embedding is not None:
                initial_similarity = float(
                    np.dot(user_embedding, item_embedding) / 
                    (np.linalg.norm(user_embedding) * np.linalg.norm(item_embedding))
                )
            
            # Score the result
            score = self.score_company(
                company=result,
                user_profile=user_profile,
                user_embedding=user_embedding,
                company_embedding=item_embedding,
                initial_similarity=initial_similarity
            )
            
            scored_results.append((result, score))
        
        # Sort by score descending
        scored_results.sort(key=lambda x: x[1], reverse=True)
        
        return scored_results


class MLReranker:
    """
    Machine learning-based reranker using LightGBM/XGBoost.
    Fine-tuned on training data for better relevance.
    """

    def __init__(self, model_path: str = None):
        """
        Initialize ML reranker.
        
        Args:
            model_path: Path to pre-trained model
        """
        self.model = None
        self.feature_names = [
            'embeddings_similarity',
            'industry_match',
            'size_match',
            'location_match',
            'salary_match',
            'skills_match',
            'company_reputation',
            'interaction_frequency'
        ]
        
        if model_path:
            self.load_model(model_path)

    def extract_features(
        self,
        result: Dict,
        user_profile: Dict,
        user_embedding: np.ndarray,
        result_embedding: np.ndarray
    ) -> np.ndarray:
        """
        Extract features from result and user profile.
        
        Returns:
            Feature vector for model inference
        """
        features = {}
        
        # Embeddings similarity
        if user_embedding is not None and result_embedding is not None:
            similarity = float(
                np.dot(user_embedding, result_embedding) /
                (np.linalg.norm(user_embedding) * np.linalg.norm(result_embedding))
            )
            features['embeddings_similarity'] = similarity
        else:
            features['embeddings_similarity'] = 0.5
        
        # Industry match
        industry_score = 1.0 if (
            user_profile.get('preferred_industries') and
            result.get('industry') in user_profile['preferred_industries']
        ) else 0.0
        features['industry_match'] = industry_score
        
        # Size match
        size_score = 1.0 if (
            user_profile.get('company_size') == result.get('size_category')
        ) else 0.0
        features['size_match'] = size_score
        
        # Location match
        location_score = 1.0 if (
            user_profile.get('location') == result.get('location') or
            result.get('remote_friendly', False)
        ) else 0.0
        features['location_match'] = location_score
        
        # Salary match
        salary_score = 0.5
        if user_profile.get('salary_min') and result.get('salary_min'):
            if result['salary_min'] >= user_profile['salary_min']:
                salary_score = 1.0
        features['salary_match'] = salary_score
        
        # Skills match
        skills_match = 0.0
        user_skills = set(user_profile.get('skills', []))
        job_skills = set(result.get('required_skills', []))
        if user_skills and job_skills:
            overlap = len(user_skills & job_skills)
            skills_match = overlap / len(job_skills)
        features['skills_match'] = skills_match
        
        # Company reputation (based on stored metrics)
        reputation = result.get('reputation_score', 0.5)
        features['company_reputation'] = reputation
        
        # Interaction frequency
        interaction_freq = 0.5 - (result.get('user_interactions_count', 0) * 0.05)
        features['interaction_frequency'] = max(0.0, min(1.0, interaction_freq))
        
        # Convert to ordered array
        feature_vector = np.array([
            features.get(fname, 0.5) for fname in self.feature_names
        ])
        
        return feature_vector

    def rerank(
        self,
        results: List[Dict],
        user_profile: Dict,
        user_embedding: np.ndarray,
        embeddings_map: Dict = None
    ) -> List[Tuple[Dict, float]]:
        """
        Rerank results using ML model.
        Falls back to simple scoring if model not available.
        """
        if self.model is None:
            logger.warning("ML model not loaded, using simple reranker")
            simple_reranker = SimpleReranker()
            return simple_reranker.rerank_results(
                results, user_profile, user_embedding, embeddings_map
            )
        
        scored_results = []
        
        for result in results:
            result_embedding = embeddings_map.get(result.get('id')) if embeddings_map else None
            
            # Extract features
            features = self.extract_features(
                result, user_profile, user_embedding, result_embedding
            )
            
            # Get prediction from model
            score = self.model.predict(features.reshape(1, -1))[0]
            
            scored_results.append((result, float(score)))
        
        # Sort by score
        scored_results.sort(key=lambda x: x[1], reverse=True)
        
        return scored_results

    def train(self, X: np.ndarray, y: np.ndarray, model_path: str = None):
        """Train the reranking model."""
        # This would require LightGBM/XGBoost setup
        # Implementation depends on your ML framework choice
        pass

    def save_model(self, path: str):
        """Save model to disk."""
        if self.model:
            with open(path, 'wb') as f:
                pickle.dump(self.model, f)
            logger.info(f"Model saved to {path}")

    def load_model(self, path: str):
        """Load model from disk."""
        with open(path, 'rb') as f:
            self.model = pickle.load(f)
        logger.info(f"Model loaded from {path}")


class HybridReranker:
    """
    Hybrid reranker combining simple heuristics and ML scoring.
    Uses simple scorer when model not available, switches to ML as it improves.
    """

    def __init__(self, ml_reranker: MLReranker = None):
        """Initialize hybrid reranker."""
        self.simple_reranker = SimpleReranker()
        self.ml_reranker = ml_reranker

    def rerank(
        self,
        results: List[Dict],
        user_profile: Dict,
        user_embedding: np.ndarray,
        embeddings_map: Dict = None,
        use_ml: bool = True
    ) -> List[Tuple[Dict, float]]:
        """
        Rerank using hybrid approach.
        
        Args:
            use_ml: Use ML model if available
        """
        if use_ml and self.ml_reranker and self.ml_reranker.model is not None:
            return self.ml_reranker.rerank(
                results, user_profile, user_embedding, embeddings_map
            )
        else:
            return self.simple_reranker.rerank_results(
                results, user_profile, user_embedding, embeddings_map
            )
