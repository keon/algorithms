"""Heap Sort

Build the heap once, then sift down only the root after each extraction.
The in-place variants use O(n log n) time and O(1) auxiliary space.
Selecting separate heap storage or copying a non-list input uses O(n) space.
"""

from __future__ import annotations

from collections.abc import Iterable
from operator import gt, lt

from algorithms.data_structures.heap import HeapFactory, heap_pop, new_heap


def max_heap_sort(
    array: Iterable[int], *, heap_factory: HeapFactory[int] | None = None
) -> list[int]:
    """Sort ascending by extracting the largest remaining value first.

    Lists are sorted in place. Other iterables yield an independent list.

    >>> max_heap_sort([3, 1, 2])
    [1, 2, 3]
    """
    return _sort(array, heap_factory, largest_first=True)


def min_heap_sort(
    array: Iterable[int], *, heap_factory: HeapFactory[int] | None = None
) -> list[int]:
    """Sort ascending by extracting the smallest remaining value first.

    Lists are sorted in place. Other iterables yield an independent list.

    >>> min_heap_sort([3, 1, 2])
    [1, 2, 3]
    """
    return _sort(array, heap_factory, largest_first=False)


def _sort(
    values: Iterable[int], factory: HeapFactory[int] | None, *, largest_first: bool
) -> list[int]:
    array = values if isinstance(values, list) else list(values)
    n = len(array)
    if factory is not None:
        if largest_first:
            heap = new_heap(factory, (-v for v in array))
            for i in range(n - 1, -1, -1):
                array[i] = -heap_pop(heap)
        else:
            heap = new_heap(factory, array)
            for i in range(n):
                array[i] = heap_pop(heap)
        return array

    precedes = gt if largest_first else lt

    def sift_down(root: int, stop: int) -> None:
        """Restore heap order in the unsorted prefix [0, stop)."""
        while (child := 2 * root + 1) < stop:
            if child + 1 < stop and precedes(array[child + 1], array[child]):
                child += 1
            if not precedes(array[child], array[root]):
                break
            array[root], array[child] = array[child], array[root]
            root = child

    for parent in range(n // 2 - 1, -1, -1):
        sift_down(parent, n)
    for end in range(n - 1, 0, -1):
        array[0], array[end] = array[end], array[0]
        sift_down(0, end)
    if not largest_first:
        array.reverse()
    return array
