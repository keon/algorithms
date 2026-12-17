"""Use either a collections.deque or a queue with the repository's FIFO API."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from typing import TypeAlias, TypeVar

from algorithms.data_structures.queue import DequeLike, QueueLike

T = TypeVar("T")
Storage: TypeAlias = deque[T] | QueueLike[T]
QueueFactory: TypeAlias = Callable[[], Storage[T]]
DequeFactory: TypeAlias = Callable[[], deque[T] | DequeLike[T]]


def check_empty(queue: Storage[T], capacity: int) -> None:
    if not isinstance(queue, (deque, QueueLike)):
        raise TypeError("Expected a FIFO queue factory")
    if len(queue):
        raise ValueError("Expected empty queue storage")
    if (
        isinstance(queue, deque)
        and queue.maxlen is not None
        and queue.maxlen < capacity
    ):
        raise ValueError("The deque is too small for this operation")


def enqueue(queue: Storage[T], value: T) -> None:
    if isinstance(queue, deque):
        queue.append(value)
    else:
        queue.enqueue(value)


def dequeue(queue: Storage[T]) -> T:
    return queue.popleft() if isinstance(queue, deque) else queue.dequeue()


def front(queue: Storage[T]) -> T:
    return queue[0] if isinstance(queue, deque) else queue.peek()


def back(queue: deque[T] | DequeLike[T]) -> T:
    return queue[-1] if isinstance(queue, deque) else queue.peek_back()


def pop_back(queue: deque[T] | DequeLike[T]) -> T:
    return queue.pop() if isinstance(queue, deque) else queue.dequeue_back()
