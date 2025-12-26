from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Union
import logging
from functools import lru_cache

from backend.config import settings

logger = logging.getLogger(__name__)


class SkillEmbedder:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SkillEmbedder, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if self._model is None:
            logger.info(f"Loading sentence transformer: {settings.SENTENCE_TRANSFORMER_MODEL}")
            self._model = SentenceTransformer(settings.SENTENCE_TRANSFORMER_MODEL)
            logger.info(
                f"Model loaded. Embedding dimension: {settings.EMBEDDING_DIMENSION}"
            )

    def encode_single(self, text: str) -> np.ndarray:
        if not text or not text.strip():
            logger.warning("Empty text provided for embedding, returning zero vector")
            return np.zeros(settings.EMBEDDING_DIMENSION)

        embedding = self._model.encode(
            [text],
            normalize_embeddings=True,
            show_progress_bar=False,
            convert_to_numpy=True,
        )[0]

        return embedding

    def encode_batch(
        self, texts: List[str], batch_size: int = 32
    ) -> np.ndarray:
        if not texts:
            logger.warning("Empty text list provided for batch encoding")
            return np.array([])

        logger.info(f"Encoding {len(texts)} texts in batches of {batch_size}")

        embeddings = self._model.encode(
            texts,
            batch_size=batch_size,
            normalize_embeddings=True,
            show_progress_bar=len(texts) > 100,
            convert_to_numpy=True,
        )

        logger.info(f"Batch encoding complete. Output shape: {embeddings.shape}")
        return embeddings

    @lru_cache(maxsize=1024)
    def encode_cached(self, text: str) -> np.ndarray:
        return self.encode_single(text)

    def get_embedding_dimension(self) -> int:
        return settings.EMBEDDING_DIMENSION


_embedder_instance: Union[SkillEmbedder, None] = None


def get_embedder() -> SkillEmbedder:
    global _embedder_instance
    if _embedder_instance is None:
        _embedder_instance = SkillEmbedder()
    return _embedder_instance
