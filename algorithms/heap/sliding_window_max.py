"""
Sliding Window Maximum

Given an array and a window size k, find the maximum element in each
sliding window using a deque that maintains decreasing order of values.

Reference: https://leetcode.com/problems/sliding-window-maximum/

Complexity:
    Time:  O(n)
    Space: O(k)
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from algorithms.queue._storage import DequeFactory
from algorithms.queue.max_sliding_window import max_sliding_window as _window_max


def max_sliding_window(
    nums: Iterable[int], k: int, *, queue_factory: DequeFactory[tuple[int, int]] = deque
) -> list[int]:
    """Find the maximum in each sliding window of size k.

    Args:
        nums: An iterable of integers.
        k: Window size.
        queue_factory: Create empty double-ended storage for the candidates.

    Returns:
        List of maximum values for each window position.

    Examples:
        >>> max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3)
        [3, 3, 5, 5, 6, 7]
    """
    return _window_max(nums, k, queue_factory=queue_factory)
