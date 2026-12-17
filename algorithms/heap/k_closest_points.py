"""K Closest Points to Origin

Keep at most k entries. Negated squared distances put the farthest
candidate at the root. Binary heaps use O(n log(k + 1)) time and O(k) space.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence
from itertools import islice
from sys import maxsize
from typing import TypeVar

from algorithms.data_structures.heap import HeapFactory, heap_pushpop, new_heap

P = TypeVar("P", bound=Sequence[int])


def k_closest(
    points: Iterable[P],
    k: int,
    origin: tuple[int, int] = (0, 0),
    *,
    heap_factory: HeapFactory[tuple[int, int, int, int, P]] = list,
) -> list[P]:
    """Select up to k original points in the heap's iteration order.

    Larger coordinates win a distance tie, as in the original tuple heap.
    The earliest of identical coordinates wins. A negative k is invalid.

    >>> k_closest([(1, 0), (-1, 0), (2, 3)], 2)
    [(-1, 0), (1, 0)]
    """
    if not isinstance(k, int) or k < 0:
        raise ValueError("k must be a nonnegative integer")
    if k == 0:
        return []

    def entries() -> Iterator[tuple[int, int, int, int, P]]:
        for index, point in enumerate(points):
            x, y = point
            distance = (x - origin[0]) ** 2 + (y - origin[1]) ** 2
            # Break ties before comparing the original point objects.
            yield -distance, x, y, -index, point

    stream = entries()
    heap = new_heap(heap_factory, islice(stream, min(k, maxsize)))
    for entry in stream:
        heap_pushpop(heap, entry)
    return [entry[-1] for entry in heap]
