"""
Sentence Embedder using Transformer-based models.

Scientific Foundation:
This module implements the Vector Space Model component of our hybrid approach.
We use sentence-transformers (Reimers & Gurevych, 2019) to map text descriptions
into dense vector representations that capture semantic meaning.

Model Choice: all-MiniLM-L6-v2
- Architecture: 6-layer MiniLM (distilled from BERT)
- Embedding dimension: 384
- Performance: 81.3% on STS benchmark
- Speed: ~3000 sentences/second on CPU
- Model size: 80MB (crucial for deployment)

Why not larger models (e.g., all-mpnet-base-v2)?
- Trade-off: 2% accuracy gain vs 3x slower inference
- For MVP: speed and deployability > marginal accuracy improvement
- 384 dimensions sufficient for skill similarity tasks
"""

from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Union
import logging
from functools import lru_cache

from backend.config import settings

logger = logging.getLogger(__name__)


class SkillEmbedder:
    """
    Wrapper around sentence-transformers for skill embedding generation.

    Design pattern: Singleton (lazy initialization)
    Rationale: Model loading is expensive (~1-2 seconds), cache single instance
    """

    _instance = None
    _model = None

    def __new__(cls):
        """Singleton pattern: ensure only one model instance exists."""
        if cls._instance is None:
            cls._instance = super(SkillEmbedder, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        """
        Initialize the sentence transformer model.

        Model is loaded lazily on first use to speed up application startup.
        """
        if self._model is None:
            logger.info(f"Loading sentence transformer: {settings.SENTENCE_TRANSFORMER_MODEL}")
            self._model = SentenceTransformer(settings.SENTENCE_TRANSFORMER_MODEL)
            logger.info(
                f"Model loaded. Embedding dimension: {settings.EMBEDDING_DIMENSION}"
            )

    def encode_single(self, text: str) -> np.ndarray:
        """
        Generate embedding for a single text input.

        Process:
        1. Tokenization: Convert text to subword tokens
        2. Transformer encoding: Generate contextualized representations
        3. Pooling: Mean pooling over token embeddings
        4. Normalization: L2 normalization for cosine similarity

        Args:
            text: Input text (skill description)

        Returns:
            np.ndarray: L2-normalized embedding vector (shape: [384])

        Example:
            >>> embedder = SkillEmbedder()
            >>> vec = embedder.encode_single("Python programming for data analysis")
            >>> vec.shape
            (384,)
        """
        if not text or not text.strip():
            logger.warning("Empty text provided for embedding, returning zero vector")
            return np.zeros(settings.EMBEDDING_DIMENSION)

        # Convert to list for batch processing (more efficient)
        embedding = self._model.encode(
            [text],
            normalize_embeddings=True,  # L2 normalization for cosine similarity
            show_progress_bar=False,
            convert_to_numpy=True,
        )[0]

        return embedding

    def encode_batch(
        self, texts: List[str], batch_size: int = 32
    ) -> np.ndarray:
        """
        Generate embeddings for multiple texts efficiently.

        Batch processing is ~10x faster than individual encoding for large datasets.

        Args:
            texts: List of text inputs
            batch_size: Number of texts to process simultaneously
                       (higher = faster but more memory)

        Returns:
            np.ndarray: Matrix of embeddings (shape: [len(texts), 384])

        Performance:
        - 100 skills: ~0.3 seconds (batched) vs ~3 seconds (sequential)
        - 1000 skills: ~2 seconds (batched) vs ~30 seconds (sequential)
        """
        if not texts:
            logger.warning("Empty text list provided for batch encoding")
            return np.array([])

        logger.info(f"Encoding {len(texts)} texts in batches of {batch_size}")

        embeddings = self._model.encode(
            texts,
            batch_size=batch_size,
            normalize_embeddings=True,
            show_progress_bar=len(texts) > 100,  # Show progress for large batches
            convert_to_numpy=True,
        )

        logger.info(f"Batch encoding complete. Output shape: {embeddings.shape}")
        return embeddings

    @lru_cache(maxsize=1024)
    def encode_cached(self, text: str) -> np.ndarray:
        """
        Cached version of encode_single for frequently accessed skills.

        LRU (Least Recently Used) cache:
        - Stores 1024 most recent embeddings in memory
        - Cache hit: O(1) lookup vs O(n) transformer inference
        - Memory usage: ~1.2MB for 1024 cached embeddings

        Use case: Repeated path queries with same skills
        """
        return self.encode_single(text)

    def get_embedding_dimension(self) -> int:
        """Return the dimensionality of embeddings."""
        return settings.EMBEDDING_DIMENSION


# Global singleton instance
_embedder_instance: Union[SkillEmbedder, None] = None


def get_embedder() -> SkillEmbedder:
    """
    Factory function to get the global embedder instance.

    This function is used for dependency injection in the API layer.

    Returns:
        SkillEmbedder: Singleton instance
    """
    global _embedder_instance
    if _embedder_instance is None:
        _embedder_instance = SkillEmbedder()
    return _embedder_instance
