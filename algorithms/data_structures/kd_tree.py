"""KD-tree — a space-partitioning tree for k-dimensional points.

Supports efficient nearest-neighbour queries.

Inspired by PR #915 (gjones1077).

For a fixed dimension, sorting each level builds the tree in O(n log^2 n) time and
O(n) space. A nearest-neighbor search can visit all n points.
"""

from __future__ import annotations

import math


class KDNode:
    """A single node in a KD-tree."""

    __slots__ = ("point", "left", "right", "axis")

    def __init__(
        self,
        point: tuple[float, ...],
        left: KDNode | None = None,
        right: KDNode | None = None,
        axis: int = 0,
    ) -> None:
        self.point = point
        self.left = left
        self.right = right
        self.axis = axis


class KDTree:
    """A k-dimensional tree built from a list of points.

    >>> tree = KDTree([(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)])
    >>> tree.nearest((9, 2))
    (8, 1)
    """

    def __init__(self, points: list[tuple[float, ...]]) -> None:
        self.k = len(points[0]) if points else 0
        if points and (not self.k or any(len(p) != self.k for p in points)):
            raise ValueError("Points must have the same positive dimension")
        self.root = self._build(list(points), depth=0)

    def _build(self, points: list[tuple[float, ...]], depth: int) -> KDNode | None:
        if not points:
            return None
        axis = depth % self.k
        points.sort(key=lambda p: p[axis])
        mid = len(points) // 2
        return KDNode(
            point=points[mid],
            left=self._build(points[:mid], depth + 1),
            right=self._build(points[mid + 1 :], depth + 1),
            axis=axis,
        )

    def nearest(self, target: tuple[float, ...]) -> tuple[float, ...] | None:
        """Return the point closest to *target*, or None for an empty tree."""
        if self.root is None:
            return None
        if len(target) != self.k:
            raise ValueError("Target dimension must match the points")
        best, _ = self._nearest(self.root, target, self.root.point, math.inf)
        return best

    def _nearest(
        self,
        node: KDNode | None,
        target: tuple[float, ...],
        best: tuple[float, ...],
        distance: float,
    ) -> tuple[tuple[float, ...], float]:
        if node is None:
            return best, distance
        dist = _sq_dist(node.point, target)
        if dist < distance:
            best, distance = node.point, dist
        axis = node.axis
        diff = target[axis] - node.point[axis]
        close, away = (node.left, node.right) if diff <= 0 else (node.right, node.left)
        best, distance = self._nearest(close, target, best, distance)
        if diff * diff < distance:
            return self._nearest(away, target, best, distance)
        return best, distance


def _sq_dist(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    return sum((x - y) ** 2 for x, y in zip(a, b, strict=True))
