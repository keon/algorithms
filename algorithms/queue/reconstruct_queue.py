"""
Reconstruct Queue by Height

Given a list of people described by (height, k) pairs where k is the
number of taller-or-equal people in front, reconstruct the queue by
sorting and inserting.

Reference: https://leetcode.com/problems/queue-reconstruction-by-height/

Complexity:
    Time:  O(n^2)
    Space: O(n)
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence


def reconstruct_queue(people: Iterable[Sequence[int]]) -> list[list[int]]:
    """Reconstruct the queue from (height, k) pairs.

    Args:
        people: Iterable of (height, k) pairs in any order.

    Returns:
        The reconstructed queue as a list of [height, k] pairs.

    Raises:
        ValueError: If the requested positions are inconsistent.

    Examples:
        >>> reconstruct_queue([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]])
        [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    """
    # A taller person is already placed when we insert a shorter one.
    ordered = sorted(((h, k) for h, k in people), key=lambda pair: (-pair[0], pair[1]))
    queue: list[list[int]] = []
    previous = None
    for height, count in ordered:
        if not 0 <= count <= len(queue) or previous == (height, count):
            raise ValueError("Inconsistent queue positions")
        queue.insert(count, [height, count])
        previous = (height, count)
    return queue
