"""Recursive segment tree for inclusive range queries.

The combining function must be associative. Empty ranges return None.
Construction takes O(n) time and space. Each query takes O(log n) time.

>>> tree = SegmentTree([2, 4, 5, 3, 4], max)
>>> tree.query(2, 4)
5
>>> tree.query(5, 6) is None
True
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Generic, TypeVar

T = TypeVar("T")


class SegmentTree(Generic[T]):
    def __init__(self, arr: Sequence[T], function: Callable[[T, T], T]) -> None:
        self.arr = arr
        self.fn = function
        # A partial final level still needs slots up to its rightmost child.
        leaves = 1 << (len(arr) - 1).bit_length() if arr else 0
        self.segment: list[T] = [arr[0]] * (2 * leaves - 1) if arr else []
        self.make_tree(0, 0, len(arr) - 1)

    def make_tree(self, i: int, left: int, r: int) -> None:
        if left == r:
            self.segment[i] = self.arr[left]
        elif left < r:
            mid = (left + r) // 2
            self.make_tree(2 * i + 1, left, mid)
            self.make_tree(2 * i + 2, mid + 1, r)
            self.segment[i] = self.fn(self.segment[2 * i + 1], self.segment[2 * i + 2])

    def __query(self, i: int, low: int, high: int, left: int, r: int) -> T:
        """Query a nonempty subrange contained in [low, high]."""
        if left == low and r == high:
            return self.segment[i]
        mid = (low + high) // 2
        if r <= mid:
            return self.__query(2 * i + 1, low, mid, left, r)
        if left > mid:
            return self.__query(2 * i + 2, mid + 1, high, left, r)
        return self.fn(
            self.__query(2 * i + 1, low, mid, left, mid),
            self.__query(2 * i + 2, mid + 1, high, mid + 1, r),
        )

    def query(self, low: int, high: int) -> T | None:
        """Combine the part of [low, high] that lies in the tree, in input order."""
        low, high = max(0, low), min(len(self.arr) - 1, high)
        if low > high:
            return None
        return self.__query(0, 0, len(self.arr) - 1, low, high)
