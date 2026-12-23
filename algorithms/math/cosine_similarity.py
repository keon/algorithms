"""
Cosine Similarity

Calculate the cosine similarity between two vectors, which measures the
cosine of the angle between them. Values range from -1 (opposite) to 1
(identical direction).

Reference: https://en.wikipedia.org/wiki/Cosine_similarity

Complexity:
    Time:  O(n)
    Space: O(n) when unpacking coordinates for hypot
"""

from __future__ import annotations

import math


def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    """Calculate cosine similarity between two vectors.

    Args:
        vec1: First vector.
        vec2: Second vector (must be same length as vec1).

    Returns:
        Cosine similarity value between -1 and 1.

    Raises:
        ValueError: If lengths differ or either vector has zero norm.

    Examples:
        >>> round(cosine_similarity([1, 1, 1], [1, 2, -1]), 15)
        0.471404520791032
    """
    if len(vec1) != len(vec2):
        raise ValueError("The two vectors must be the same length")
    norm_a = math.hypot(*vec1)
    norm_b = math.hypot(*vec2)
    if not norm_a or not norm_b:
        raise ValueError("Cosine similarity is undefined for zero vectors")
    return sum((a / norm_a) * (b / norm_b) for a, b in zip(vec1, vec2, strict=True))
