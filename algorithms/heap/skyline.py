"""Skyline Problem

Sweep the endpoints of buildings in coordinate order. A binary heap
uses O(n log n) time and O(n) space.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from itertools import groupby
from operator import itemgetter

from algorithms.data_structures.heap import (
    HeapFactory,
    heap_peek,
    heap_pop,
    heap_push,
    new_heap,
)


def get_skyline(
    lrh: Iterable[Sequence[int]], *, heap_factory: HeapFactory[tuple[int, int]] = list
) -> list[list[int]]:
    """Return [x, height] changes for (left, right, height) triples in any order.

    Buildings cover [left, right). Zero-width and zero-height buildings
    have no effect. Negative widths or heights raise ValueError.

    >>> get_skyline([[2, 9, 10], [3, 7, 15]])
    [[2, 10], [3, 15], [7, 10], [9, 0]]
    """
    live = new_heap(heap_factory)
    events = []
    for left, right, height in lrh:
        if right < left or height < 0:
            raise ValueError("Building width and height must be nonnegative")
        if left < right and height:
            events.append((left, -height, right))
            events.append((right, 0, right))

    skyline: list[list[int]] = []
    events.sort()
    for x, changes in groupby(events, key=itemgetter(0)):
        # Apply every change at x before emitting a single height.
        for _, negative_height, right in changes:
            if negative_height:
                heap_push(live, (negative_height, right))
        while live and heap_peek(live)[1] <= x:
            heap_pop(live)
        height = -heap_peek(live)[0] if live else 0
        if not skyline or height != skyline[-1][1]:
            skyline.append([x, height])
    return skyline
