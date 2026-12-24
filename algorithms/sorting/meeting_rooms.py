"""Check whether half-open meeting intervals overlap.

Sorting a copy takes O(n log n) time and O(n) space. Empty schedules and
meetings that only touch at an endpoint are allowed.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Protocol


class _Interval(Protocol):
    @property
    def start(self) -> float: ...

    @property
    def end(self) -> float: ...


def can_attend_meetings(intervals: Iterable[_Interval | Sequence[float]]) -> bool:
    """Accept objects with start and end attributes or numeric pairs.

    >>> can_attend_meetings([[0, 30], [5, 10], [15, 20]])
    False
    >>> can_attend_meetings([(7, 10), (2, 7)])
    True
    """
    times = []
    for interval in intervals:
        if isinstance(interval, Sequence):
            start, end = interval
        else:
            start, end = interval.start, interval.end
        times.append((start, end))
    times.sort()
    return all(times[i - 1][1] <= times[i][0] for i in range(1, len(times)))
