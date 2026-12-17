"""Interleave two iterables using a FIFO of active iterators.

The iterator keeps O(1) pending entries and uses O(1) queue operations per item,
in addition to advancing the source.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable, Iterator
from typing import TypeVar

from ._storage import QueueFactory, check_empty, dequeue, enqueue

T = TypeVar("T")


class ZigZagIterator(Iterator[T]):
    """Alternate values until both inputs are exhausted.

    Keep one pending value per input. This also supports one-shot streams.

    >>> it = ZigZagIterator([1, 2], [3, 4, 5])
    >>> it.next()
    1
    >>> it.next()
    3
    """

    def __init__(
        self,
        v1: Iterable[T],
        v2: Iterable[T],
        *,
        queue_factory: QueueFactory[tuple[T, Iterator[T]]] = deque,
    ) -> None:
        self.queue = queue_factory()
        check_empty(self.queue, 2)
        self._advance(iter(v1))
        self._advance(iter(v2))

    def __setstate__(self, state: dict[str, object]) -> None:
        """Resume the previous deque-of-deques format in its current order."""
        self.__dict__.update(state)
        saved = state["queue"]
        if isinstance(saved, deque) and saved and isinstance(saved[0], deque):
            self.queue = deque()
            for remaining in saved:
                self._advance(iter(remaining))

    def _advance(self, source: Iterator[T]) -> None:
        try:
            value = next(source)
        except StopIteration:
            return
        enqueue(self.queue, (value, source))

    def __next__(self) -> T:
        if not self.has_next():
            raise StopIteration
        return self.next()

    def next(self) -> T:
        """Return the next value. The legacy method raises IndexError when empty."""
        value, source = dequeue(self.queue)
        self._advance(source)
        return value

    def has_next(self) -> bool:
        return bool(self.queue)
