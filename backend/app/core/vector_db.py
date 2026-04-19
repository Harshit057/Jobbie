"""
Vector database implementation using FAISS for efficient similarity search.
Handles indexing and retrieval of embeddings.
"""

import os
import numpy as np
import pickle
import logging
from pathlib import Path
from typing import List, Tuple, Dict
import faiss

logger = logging.getLogger(__name__)


class VectorDatabase:
    """
    FAISS-based vector database for similarity search.
    Stores and retrieves embeddings efficiently.
    """

    def __init__(
        self,
        name: str,
        embedding_dim: int = 384,
        index_type: str = "flat",
        data_dir: str = "./data/vectors"
    ):
        """
        Initialize vector database.
        
        Args:
            name: Name of the index (e.g., 'companies', 'jobs', 'users')
            embedding_dim: Dimension of embedding vectors
            index_type: Type of FAISS index ('flat', 'ivf', 'hnsw')
            data_dir: Directory to store index files
        """
        self.name = name
        self.embedding_dim = embedding_dim
        self.index_type = index_type
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.index_path = self.data_dir / f"{name}.index"
        self.metadata_path = self.data_dir / f"{name}_metadata.pkl"
        
        # Initialize or load index
        if self.index_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            with open(self.metadata_path, 'rb') as f:
                self.metadata = pickle.load(f)
            logger.info(f"Loaded index '{name}' with {self.index.ntotal} vectors")
        else:
            self._create_index()
            self.metadata = {}  # Maps faiss_id -> object_id
            logger.info(f"Created new index '{name}'")

    def _create_index(self):
        """Create FAISS index based on type."""
        if self.index_type == "flat":
            # Exact search, no compression
            self.index = faiss.IndexFlatL2(self.embedding_dim)
        
        elif self.index_type == "ivf":
            # Inverted File, faster but approximate
            # Use 8 clusters for small datasets, increase for larger ones
            nlist = max(8, int(np.sqrt(10000)))
            quantizer = faiss.IndexFlatL2(self.embedding_dim)
            self.index = faiss.IndexIVFFlat(quantizer, self.embedding_dim, nlist)
        
        elif self.index_type == "hnsw":
            # HNSW - hierarchical structure, good for high-recall
            self.index = faiss.IndexHNSWFlat(self.embedding_dim, 32)
        
        else:
            raise ValueError(f"Unknown index type: {self.index_type}")

    def add(
        self,
        embeddings: np.ndarray,
        ids: List[str],
        metadata: Dict = None
    ) -> None:
        """
        Add embeddings to the index.
        
        Args:
            embeddings: Array of shape (n_samples, embedding_dim)
            ids: List of object IDs corresponding to embeddings
            metadata: Additional metadata for each embedding
        """
        if embeddings.shape[1] != self.embedding_dim:
            raise ValueError(
                f"Embedding dimension mismatch. Expected {self.embedding_dim}, "
                f"got {embeddings.shape[1]}"
            )
        
        # Convert to float32 (required by FAISS)
        embeddings = embeddings.astype(np.float32)
        
        # Train the index if needed (for IVF)
        if self.index_type == "ivf" and not self.index.is_trained:
            logger.info(f"Training IVF index with {embeddings.shape[0]} samples...")
            self.index.train(embeddings)
        
        # Get current size before adding
        current_size = self.index.ntotal
        
        # Add to index
        self.index.add(embeddings)
        
        # Store metadata mapping faiss_id -> object_id
        for i, obj_id in enumerate(ids):
            faiss_id = current_size + i
            self.metadata[faiss_id] = {
                'id': obj_id,
                'metadata': metadata.get(obj_id, {}) if metadata else {}
            }
        
        logger.info(f"Added {len(ids)} vectors to index '{self.name}'")
        self.save()

    def search(
        self,
        query_embedding: np.ndarray,
        k: int = 10,
        threshold: float = None
    ) -> List[Tuple[str, float]]:
        """
        Search for similar vectors.
        
        Args:
            query_embedding: Query vector of shape (embedding_dim,)
            k: Number of neighbors to return
            threshold: Minimum similarity threshold (if provided)
            
        Returns:
            List of (object_id, distance) tuples sorted by distance
        """
        if len(query_embedding.shape) == 1:
            query_embedding = query_embedding.reshape(1, -1)
        
        query_embedding = query_embedding.astype(np.float32)
        
        # Search
        distances, indices = self.index.search(query_embedding, k)
        
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx == -1:  # Invalid result
                continue
            
            if int(idx) in self.metadata:
                obj_id = self.metadata[int(idx)]['id']
                # Convert L2 distance to similarity (0-1 range, higher is better)
                similarity = 1.0 / (1.0 + dist)
                
                if threshold is None or similarity >= threshold:
                    results.append((obj_id, float(similarity)))
        
        return results

    def batch_search(
        self,
        query_embeddings: np.ndarray,
        k: int = 10,
        threshold: float = None
    ) -> List[List[Tuple[str, float]]]:
        """
        Search for multiple queries at once.
        
        Returns:
            List of result lists, one per query
        """
        query_embeddings = query_embeddings.astype(np.float32)
        
        distances, indices = self.index.search(query_embeddings, k)
        
        all_results = []
        for dist_row, idx_row in zip(distances, indices):
            results = []
            for dist, idx in zip(dist_row, idx_row):
                if idx == -1:
                    continue
                
                if int(idx) in self.metadata:
                    obj_id = self.metadata[int(idx)]['id']
                    similarity = 1.0 / (1.0 + dist)
                    
                    if threshold is None or similarity >= threshold:
                        results.append((obj_id, float(similarity)))
            
            all_results.append(results)
        
        return all_results

    def update(
        self,
        embeddings: np.ndarray,
        ids: List[str],
        metadata: Dict = None
    ) -> None:
        """
        Update existing embeddings (remove old, add new).
        """
        # This is a limitation of FAISS - we need to rebuild
        # For now, store new data and rebuild periodically
        logger.warning("FAISS doesn't support in-place updates. Consider rebuild pipeline.")
        self.add(embeddings, ids, metadata)

    def delete(self, obj_ids: List[str]) -> None:
        """
        Mark objects as deleted (soft delete via metadata).
        For hard delete, rebuild index is needed.
        """
        for faiss_id, data in self.metadata.items():
            if data['id'] in obj_ids:
                data['deleted'] = True
        
        self.save()
        logger.info(f"Marked {len(obj_ids)} vectors as deleted")

    def rebuild_index(self, kept_ids: List[str] = None) -> None:
        """
        Rebuild index, optionally filtering to kept_ids.
        Useful after many deletions or to remove duplicates.
        """
        logger.info(f"Rebuilding index '{self.name}'...")
        
        # Collect all embeddings and IDs
        embeddings_list = []
        ids_list = []
        
        for faiss_id in sorted(self.metadata.keys()):
            data = self.metadata[faiss_id]
            
            # Skip deleted or unwanted items
            if data.get('deleted'):
                continue
            
            if kept_ids and data['id'] not in kept_ids:
                continue
            
            # For now, we'd need to retrieve from DB or store embeddings
            # This is a simplified version
            ids_list.append(data['id'])
        
        # In practice, would need to reload embeddings from database
        logger.info(f"Rebuild would keep {len(ids_list)} vectors")

    def save(self) -> None:
        """Save index and metadata to disk."""
        faiss.write_index(self.index, str(self.index_path))
        
        with open(self.metadata_path, 'wb') as f:
            pickle.dump(self.metadata, f)
        
        logger.info(f"Saved index '{self.name}' to {self.index_path}")

    def get_size(self) -> int:
        """Get number of vectors in index."""
        return self.index.ntotal

    def get_metadata(self, obj_id: str) -> Dict:
        """Get metadata for an object ID."""
        for faiss_id, data in self.metadata.items():
            if data['id'] == obj_id:
                return data.get('metadata', {})
        return {}


class VectorDatabaseManager:
    """Manager for multiple vector indices."""

    def __init__(self, data_dir: str = "./data/vectors"):
        """Initialize manager."""
        self.data_dir = data_dir
        self.indices: Dict[str, VectorDatabase] = {}

    def get_or_create(
        self,
        name: str,
        embedding_dim: int = 384,
        index_type: str = "flat"
    ) -> VectorDatabase:
        """Get existing index or create new one."""
        if name not in self.indices:
            self.indices[name] = VectorDatabase(
                name=name,
                embedding_dim=embedding_dim,
                index_type=index_type,
                data_dir=self.data_dir
            )
        
        return self.indices[name]

    def get(self, name: str) -> VectorDatabase:
        """Get existing index."""
        if name not in self.indices:
            raise ValueError(f"Index '{name}' not found")
        return self.indices[name]

    def list_indices(self) -> List[str]:
        """List all available indices."""
        return list(self.indices.keys())
