"""Sliding Window Maximum

Use a monotonic deque by default, or a heap of negated values and indices.
Both paths read the input once and use O(k) auxiliary space.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from algorithms.data_structures.heap import (
    HeapFactory,
    heap_peek,
    heap_pop,
    heap_push,
    new_heap,
)
from algorithms.queue._storage import DequeFactory
from algorithms.queue.max_sliding_window import max_sliding_window as _window_max


def max_sliding_window(
    nums: Iterable[int],
    k: int,
    *,
    queue_factory: DequeFactory[tuple[int, int]] | None = None,
    heap_factory: HeapFactory[tuple[int, int]] | None = None,
) -> list[int]:
    """Find each window maximum in O(n) with a deque or O(n log(k+1)) with a heap.

    Provide at most one storage factory. Heap storage may be rebuilt
    periodically, so the factory must return a fresh heap on each call.

    >>> max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3)
    [3, 3, 5, 5, 6, 7]
    """
    if heap_factory is None:
        factory = deque if queue_factory is None else queue_factory
        return _window_max(nums, k, queue_factory=factory)
    if queue_factory is not None:
        raise ValueError("Choose either heap_factory or queue_factory")
    if not isinstance(k, int) or k <= 0:
        raise ValueError("Window size must be a positive integer")

    heap = new_heap(heap_factory)
    result = []
    for i, value in enumerate(nums):
        while heap and heap_peek(heap)[1] <= i - k:
            heap_pop(heap)
        # Expired entries below the root can otherwise accumulate forever
        # on increasing streams. Each rebuild follows at least k insertions.
        if len(heap) >= 2 * k:
            heap = new_heap(heap_factory, (e for e in heap if e[1] > i - k))
        heap_push(heap, (-value, i))
        if i >= k - 1:
            result.append(-heap_peek(heap)[0])
    return result
