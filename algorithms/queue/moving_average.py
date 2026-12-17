"""Moving average over a fixed window, with O(1) amortized work per value."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable

from ._storage import QueueFactory, Storage, check_empty, dequeue, enqueue


class MovingAverage:
    """Compute sliding averages using a running total and FIFO storage.

    >>> m = MovingAverage(3)
    >>> m.next(1)
    1.0
    >>> m.next(10)
    5.5
    """

    def __init__(
        self, size: int, *, queue_factory: QueueFactory[int] | None = None
    ) -> None:
        if not isinstance(size, int) or size <= 0:
            raise ValueError("Window size must be a positive integer")
        self.queue: Storage[int] = (
            deque(maxlen=size) if queue_factory is None else queue_factory()
        )
        check_empty(self.queue, size)
        self._size = size
        self._total = 0

    def __setstate__(self, state: dict[str, object]) -> None:
        """Older versions stored only a bounded deque."""
        self.__dict__.update(state)
        if "_size" not in state:
            assert isinstance(self.queue, deque) and self.queue.maxlen is not None
            self._size = self.queue.maxlen
            self._total = sum(self.queue)

    def next(self, val: int) -> float:
        """Add one value and average the most recent values seen so far."""
        if len(self.queue) == self._size:
            self._total -= dequeue(self.queue)
        enqueue(self.queue, val)
        self._total += val
        return self._total / len(self.queue)

    def extend(self, values: Iterable[int]) -> list[float]:
        """Process a stream in order, continuing from the current window."""
        return [self.next(value) for value in values]
