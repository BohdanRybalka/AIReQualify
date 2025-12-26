import numpy as np
from typing import List, Tuple
from sklearn.metrics.pairwise import cosine_similarity
import logging

logger = logging.getLogger(__name__)


class SimilarityCalculator:
    @staticmethod
    def cosine_similarity_pairwise(
        embedding1: np.ndarray, embedding2: np.ndarray
    ) -> float:
        if embedding1.shape != embedding2.shape:
            raise ValueError(
                f"Embedding dimensions must match: {embedding1.shape} vs {embedding2.shape}"
            )

        similarity = np.dot(embedding1, embedding2)

        similarity = np.clip(similarity, -1.0, 1.0)

        return float(similarity)

    @staticmethod
    def semantic_distance(
        embedding1: np.ndarray, embedding2: np.ndarray
    ) -> float:
        similarity = SimilarityCalculator.cosine_similarity_pairwise(
            embedding1, embedding2
        )
        distance = 1.0 - similarity

        logger.debug(
            f"Calculated semantic distance: {distance:.4f} (similarity: {similarity:.4f})"
        )

        return float(distance)

    @staticmethod
    def find_k_nearest_neighbors(
        query_embedding: np.ndarray,
        candidate_embeddings: np.ndarray,
        k: int = 5,
        threshold: float = 0.0,
    ) -> List[Tuple[int, float]]:
        if len(candidate_embeddings) == 0:
            logger.warning("No candidate embeddings provided")
            return []

        query_2d = query_embedding.reshape(1, -1)

        similarities = cosine_similarity(query_2d, candidate_embeddings)[0]

        valid_indices = np.where(similarities >= threshold)[0]
        valid_similarities = similarities[valid_indices]

        sorted_indices = np.argsort(valid_similarities)[::-1]

        top_k_indices = sorted_indices[:k]

        results = [
            (int(valid_indices[i]), float(valid_similarities[i]))
            for i in top_k_indices
        ]

        logger.debug(
            f"Found {len(results)} neighbors above threshold {threshold:.2f}"
        )

        return results

    @staticmethod
    def calculate_coherence(embeddings: List[np.ndarray]) -> float:
        if len(embeddings) < 2:
            logger.warning("Need at least 2 embeddings to calculate coherence")
            return 1.0

        similarities = []
        for i in range(len(embeddings) - 1):
            sim = SimilarityCalculator.cosine_similarity_pairwise(
                embeddings[i], embeddings[i + 1]
            )
            similarities.append(sim)

        coherence = np.mean(similarities)

        logger.info(
            f"Path coherence: {coherence:.3f} "
            f"(based on {len(similarities)} transitions)"
        )

        return float(coherence)

    @staticmethod
    def similarity_matrix(embeddings: np.ndarray) -> np.ndarray:
        return cosine_similarity(embeddings)
