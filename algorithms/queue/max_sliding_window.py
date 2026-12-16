"""
Max Sliding Window (Deque-based)

Given an iterable and a window size k, find the maximum element in each
sliding window using a monotonic deque that stores indices and values
in decreasing order of their values.

Reference: https://leetcode.com/problems/sliding-window-maximum/

Complexity:
    Time:  O(n)
    Space: O(k)
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from algorithms.data_structures.queue import DequeLike

from ._storage import DequeFactory, back, check_empty, dequeue, enqueue, front, pop_back


def max_sliding_window(
    arr: Iterable[int], k: int, *, queue_factory: DequeFactory[tuple[int, int]] = deque
) -> list[int]:
    """Find the maximum in each sliding window of size k.

    Uses a deque to maintain indices of useful elements in decreasing
    order. The front of the deque always holds the index of the current
    window maximum.

    Args:
        arr: An iterable of integers, read once in iteration order.
        k: Window size.
        queue_factory: Create empty double-ended storage for the candidates.

    Returns:
        List of maximum values for each window position.

    Examples:
        >>> max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3)
        [3, 3, 5, 5, 6, 7]
    """
    if not isinstance(k, int) or k <= 0:
        raise ValueError("Window size must be a positive integer")
    candidates = queue_factory()
    if not isinstance(candidates, (deque, DequeLike)):
        raise TypeError("Sliding windows require a double-ended queue")
    check_empty(candidates, k)
    result: list[int] = []
    for i, value in enumerate(arr):
        if candidates and front(candidates)[0] <= i - k:
            dequeue(candidates)
        while candidates and back(candidates)[1] <= value:
            pop_back(candidates)
        enqueue(candidates, (i, value))
        if i >= k - 1:
            result.append(front(candidates)[1])
    return result
