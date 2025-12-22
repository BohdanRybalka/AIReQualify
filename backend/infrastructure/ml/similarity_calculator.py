"""
Similarity Calculator for skill vectors.

Mathematical Foundation:
This module implements distance and similarity metrics in vector space.

Primary metric: Cosine Similarity
    cos(θ) = (A · B) / (||A|| × ||B||)

Why cosine over Euclidean distance?
1. Direction matters more than magnitude for semantic similarity
2. Normalized embeddings → cosine similarity = dot product
3. Invariant to vector scaling (consistent across different model outputs)

Semantic distance:
    distance = 1 - similarity
    Range: [0, 2] where 0 = identical, 2 = opposite
"""

import numpy as np
from typing import List, Tuple
from sklearn.metrics.pairwise import cosine_similarity
import logging

logger = logging.getLogger(__name__)


class SimilarityCalculator:
    """
    Calculates semantic similarity and distance between skill embeddings.

    All methods assume L2-normalized input vectors for computational efficiency.
    """

    @staticmethod
    def cosine_similarity_pairwise(
        embedding1: np.ndarray, embedding2: np.ndarray
    ) -> float:
        """
        Calculate cosine similarity between two embeddings.

        Mathematical formula:
            similarity = Σ(a_i × b_i) / (√Σ(a_i²) × √Σ(b_i²))

        For normalized vectors (||a|| = ||b|| = 1):
            similarity = Σ(a_i × b_i) = a · b

        Args:
            embedding1: First embedding vector (shape: [d])
            embedding2: Second embedding vector (shape: [d])

        Returns:
            float: Similarity in range [-1, 1]
                   1.0 = identical direction
                   0.0 = orthogonal (unrelated)
                  -1.0 = opposite direction (rare in practice)

        Example:
            >>> vec1 = np.array([0.5, 0.5, 0.5, 0.5])  # L2 norm = 1
            >>> vec2 = np.array([0.5, 0.5, 0.5, 0.5])
            >>> SimilarityCalculator.cosine_similarity_pairwise(vec1, vec2)
            1.0
        """
        # Validate inputs
        if embedding1.shape != embedding2.shape:
            raise ValueError(
                f"Embedding dimensions must match: {embedding1.shape} vs {embedding2.shape}"
            )

        # For normalized vectors, cosine similarity = dot product
        # This is much faster than sklearn's cosine_similarity for single pairs
        similarity = np.dot(embedding1, embedding2)

        # Clamp to valid range (numerical errors can cause slight overflow)
        similarity = np.clip(similarity, -1.0, 1.0)

        return float(similarity)

    @staticmethod
    def semantic_distance(
        embedding1: np.ndarray, embedding2: np.ndarray
    ) -> float:
        """
        Calculate semantic distance (inverse of similarity).

        Distance metric properties:
        1. Non-negativity: d(a,b) ≥ 0
        2. Symmetry: d(a,b) = d(b,a)
        3. Triangle inequality: d(a,c) ≤ d(a,b) + d(b,c)

        Formula:
            distance = 1 - cosine_similarity

        Range: [0, 2]
            0.0 = identical skills
            1.0 = orthogonal (completely unrelated)
            2.0 = opposite (rare)

        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector

        Returns:
            float: Semantic distance

        Use case: This distance is used as the primary component in graph edge weights
        """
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
        """
        Find k most similar skills to a query skill.

        Algorithm:
        1. Compute cosine similarity to all candidates: O(n×d)
        2. Sort by similarity: O(n log n)
        3. Return top k: O(k)

        Total complexity: O(n×d + n log n)

        Args:
            query_embedding: Target skill embedding (shape: [d])
            candidate_embeddings: Matrix of candidate embeddings (shape: [n, d])
            k: Number of neighbors to return
            threshold: Minimum similarity threshold (filter weak connections)

        Returns:
            List of (index, similarity) tuples, sorted by similarity (descending)

        Example use case:
            For skill "Python Basics", find 5 most related skills to create
            potential graph edges.
        """
        if len(candidate_embeddings) == 0:
            logger.warning("No candidate embeddings provided")
            return []

        # Reshape query to 2D for sklearn
        query_2d = query_embedding.reshape(1, -1)

        # Compute similarities for all candidates at once
        # Shape: [1, n] → we take [0] to get [n]
        similarities = cosine_similarity(query_2d, candidate_embeddings)[0]

        # Filter by threshold
        valid_indices = np.where(similarities >= threshold)[0]
        valid_similarities = similarities[valid_indices]

        # Sort by similarity (descending)
        sorted_indices = np.argsort(valid_similarities)[::-1]

        # Take top k
        top_k_indices = sorted_indices[:k]

        # Build result list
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
        """
        Calculate semantic coherence of a skill sequence.

        Definition: Average cosine similarity between consecutive skills in a path.

        High coherence (>0.7): Smooth learning progression
        Medium coherence (0.4-0.7): Reasonable transitions
        Low coherence (<0.4): Jumps between unrelated topics

        Formula:
            coherence = (1 / (n-1)) × Σ similarity(skill_i, skill_{i+1})

        Args:
            embeddings: Ordered list of skill embeddings in learning path

        Returns:
            float: Average similarity in range [0, 1]

        Use case: Quality metric for evaluating generated learning paths
        """
        if len(embeddings) < 2:
            logger.warning("Need at least 2 embeddings to calculate coherence")
            return 1.0  # Single skill = perfect coherence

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
        """
        Compute pairwise similarity matrix for all embeddings.

        Result is a symmetric matrix where entry (i,j) is the similarity
        between embedding i and embedding j.

        Args:
            embeddings: Matrix of embeddings (shape: [n, d])

        Returns:
            np.ndarray: Similarity matrix (shape: [n, n])

        Use case: Precompute all similarities for graph construction
        Complexity: O(n² × d)

        Note: For large datasets (n > 10,000), consider approximate methods
        """
        return cosine_similarity(embeddings)
