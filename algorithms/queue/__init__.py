"""Queue-based algorithm implementations."""

from __future__ import annotations

from algorithms.data_structures.priority_queue import (
    HeapPriorityQueue,
    PriorityQueue,
    PriorityQueueNode,
)
from algorithms.data_structures.queue import (
    AbstractQueue,
    ArrayQueue,
    DequeLike,
    LinkedListQueue,
    QueueLike,
    QueueNode,
    queue_values,
)

from .max_sliding_window import max_sliding_window
from .moving_average import MovingAverage
from .reconstruct_queue import reconstruct_queue
from .zigzagiterator import ZigZagIterator

__all__ = [
    "QueueLike",
    "DequeLike",
    "queue_values",
    "HeapPriorityQueue",
    "AbstractQueue",
    "ArrayQueue",
    "LinkedListQueue",
    "MovingAverage",
    "PriorityQueue",
    "PriorityQueueNode",
    "QueueNode",
    "ZigZagIterator",
    "max_sliding_window",
    "reconstruct_queue",
]
