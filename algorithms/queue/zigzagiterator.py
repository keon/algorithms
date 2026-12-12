"""
Zigzag Iterator

Interleave elements from two lists in a zigzag fashion. Elements are
yielded alternately from each list until both are exhausted.

Reference: https://leetcode.com/problems/zigzag-iterator/

Complexity:
    Time:  O(1) per next() call, O(n) total
    Space: O(1) auxiliary
"""

from __future__ import annotations

from collections import deque


class ZigZagIterator:
    """Iterator that interleaves elements from two lists.

    Examples:
        >>> it = ZigZagIterator([1, 2], [3, 4, 5])
        >>> it.next()
        1
        >>> it.next()
        3
        >>> values = [4, 5]
        >>> it = ZigZagIterator([], values)
        >>> it.next(), it.next(), it.has_next()
        (4, 5, False)
        >>> values
        [4, 5]
    """

    def __init__(self, v1: list[int], v2: list[int]) -> None:
        """Initialize with two lists without modifying them.

        Args:
            v1: First input list.
            v2: Second input list.
        """
        self.queue: deque[tuple[list[int], int]] = deque(
            (lst, 0) for lst in (v1, v2) if lst
        )

    def next(self) -> int:
        """Return the next element in zigzag order.

        Returns:
            The next interleaved element.
        """
        values, index = self.queue.popleft()
        if index + 1 < len(values):
            self.queue.append((values, index + 1))
        return values[index]

    def has_next(self) -> bool:
        """Check if there are more elements.

        Returns:
            True if elements remain, False otherwise.
        """
        return bool(self.queue)
