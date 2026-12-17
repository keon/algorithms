"""Iterative segment tree for inclusive range queries and point updates.

The combining function must be associative. Empty ranges return None.
Construction takes O(n) time and space. Updates and queries take O(log n).

>>> tree = SegmentTree([2, 4, 5, 3, 4], max)
>>> tree.query(2, 4)
5
>>> tree.update(3, 6)
>>> tree.query(0, 3)
6
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Generic, TypeVar

T = TypeVar("T")


class SegmentTree(Generic[T]):
    def __init__(self, arr: Sequence[T], function: Callable[[T, T], T]) -> None:
        self.size = len(arr)
        self.tree: list[T | None] = [None] * self.size
        self.tree.extend(arr)
        self.fn = function
        self.build_tree()

    def _combine(self, a: T | None, b: T | None) -> T | None:
        """None denotes an empty segment, with no contribution to the result."""
        if a is None:
            return b
        if b is None:
            return a
        return self.fn(a, b)

    def build_tree(self) -> None:
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self._combine(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, p: int, v: T) -> None:
        """Replace the value at zero-based position p."""
        if not 0 <= p < self.size:
            raise IndexError("Segment tree index out of range")
        p += self.size
        self.tree[p] = v
        while p > 1:
            p //= 2
            self.tree[p] = self._combine(self.tree[2 * p], self.tree[2 * p + 1])

    def query(self, left: int, r: int) -> T | None:
        """Combine the part of [left, r] that lies in the tree, in input order."""
        left = max(0, left) + self.size
        r = min(self.size - 1, r) + self.size
        prefix: T | None = None
        suffix: T | None = None
        while left <= r:
            if left % 2 == 1:
                prefix = self._combine(prefix, self.tree[left])
            if r % 2 == 0:
                suffix = self._combine(self.tree[r], suffix)
            left, r = (left + 1) // 2, (r - 1) // 2
        return self._combine(prefix, suffix)
