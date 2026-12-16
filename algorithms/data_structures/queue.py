"""
Queue Abstract Data Type

Implementations of the queue ADT using both a resizable array and a
linked list. Both support enqueue, dequeue, peek, is_empty, len, and iter.

Reference: https://en.wikipedia.org/wiki/Queue_(abstract_data_type)

Complexity:
    Time:  O(1) for enqueue/dequeue/peek (amortized for ArrayQueue)
    Space: O(n)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable, Iterator
from typing import Generic, Protocol, TypeVar, cast, runtime_checkable

T = TypeVar("T")


@runtime_checkable
class QueueLike(Protocol[T]):
    """A FIFO queue whose iterator visits the front first without consuming it."""

    def __iter__(self) -> Iterator[T]: ...
    def __len__(self) -> int: ...
    def enqueue(self, value: T, /) -> None: ...
    def dequeue(self) -> T: ...
    def peek(self) -> T: ...


@runtime_checkable
class DequeLike(QueueLike[T], Protocol[T]):
    """A queue that also supports constant-time access at the other end."""

    def enqueue_front(self, value: T, /) -> None: ...
    def dequeue_back(self) -> T: ...
    def peek_back(self) -> T: ...


def queue_values(queue: Iterable[T]) -> list[T]:
    """Snapshot values in dequeue order, front first."""
    return list(queue)


class AbstractQueue(ABC, Generic[T]):
    """Abstract base class for queue implementations."""

    def __init__(self) -> None:
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        """Check if the queue is empty.

        Returns:
            True if the queue has no elements.
        """
        return self._size == 0

    @abstractmethod
    def enqueue(self, value: T) -> None:
        pass

    @abstractmethod
    def dequeue(self) -> T:
        pass

    @abstractmethod
    def peek(self) -> T:
        pass

    @abstractmethod
    def __iter__(self) -> Iterator[T]:
        pass


class ArrayQueue(AbstractQueue[T]):
    """Queue implemented with a dynamic array.

    Examples:
        >>> q = ArrayQueue()
        >>> q.enqueue(1)
        >>> q.dequeue()
        1
    """

    def __init__(self, capacity: int = 10) -> None:
        """Initialize with a resizable circular array.

        Args:
            capacity: Initial capacity of the underlying array.
        """
        if capacity < 0:
            raise ValueError("Initial capacity cannot be negative")
        super().__init__()
        self._array: list[T | None] = [None] * capacity
        self._front = 0
        self._rear = 0

    @classmethod
    def from_queue(cls, queue: Iterable[T]) -> ArrayQueue[T]:
        """Copy a queue without changing its removal order."""
        result = cls()
        for value in queue:
            result.enqueue(value)
        return result

    def __iter__(self) -> Iterator[T]:
        for offset in range(self._size):
            yield cast(T, self._array[(self._front + offset) % len(self._array)])

    def enqueue(self, value: T) -> None:
        """Add an item to the rear of the queue.

        Args:
            value: The value to enqueue.
        """
        if self._size == len(self._array):
            self._expand()
        self._array[self._rear] = value
        self._rear = (self._rear + 1) % len(self._array)
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item.

        Returns:
            The front element.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        value = cast(T, self._array[self._front])
        self._array[self._front] = None
        self._front = (self._front + 1) % len(self._array)
        self._size -= 1
        return value

    def peek(self) -> T:
        """Return the front element without removing it.

        Returns:
            The front element.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        return cast(T, self._array[self._front])

    def enqueue_front(self, value: T) -> None:
        """Insert before the current front, expanding before wrapping."""
        if self._size == len(self._array):
            self._expand()
        self._front = (self._front - 1) % len(self._array)
        self._array[self._front] = value
        self._size += 1

    def peek_back(self) -> T:
        if self.is_empty():
            raise IndexError("Queue is empty")
        return cast(T, self._array[self._rear - 1])

    def dequeue_back(self) -> T:
        value = self.peek_back()
        self._rear = (self._rear - 1) % len(self._array)
        self._array[self._rear] = None
        self._size -= 1
        return value

    def _expand(self) -> None:
        """Double the size of the underlying array."""
        self._array = list(self) + [None] * max(1, self._size)
        self._front = 0
        self._rear = self._size


class QueueNode(Generic[T]):
    """A single node in a linked-list-based queue."""

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: QueueNode[T] | None = None
        self.prev: QueueNode[T] | None = None

    @property
    def val(self) -> T:
        """Expose the payload for linked list queries."""
        return self.value

    @val.setter
    def val(self, value: T) -> None:
        self.value = value


class LinkedListQueue(AbstractQueue[T]):
    """Double-ended queue implemented with a doubly linked list.

    Examples:
        >>> q = LinkedListQueue()
        >>> q.enqueue(1)
        >>> q.dequeue()
        1
    """

    def __init__(self) -> None:
        super().__init__()
        self._front: QueueNode[T] | None = None
        self._rear: QueueNode[T] | None = None

    @classmethod
    def from_queue(cls, queue: Iterable[T]) -> LinkedListQueue[T]:
        """Copy a queue without changing its removal order."""
        result = cls()
        for value in queue:
            result.enqueue(value)
        return result

    def __iter__(self) -> Iterator[T]:
        probe = self._front
        while probe is not None:
            yield probe.value
            probe = probe.next

    def __setstate__(self, state: dict[str, object]) -> None:
        """Restore backward links when reading older singly linked queues."""
        self.__dict__.update(state)
        previous = None
        node = self._front
        while node is not None:
            node.prev = previous
            previous, node = node, node.next

    def enqueue(self, value: T) -> None:
        """Append an item at the rear."""
        node = QueueNode(value)
        node.prev = self._rear
        if self._rear is None:
            self._front = node
        else:
            self._rear.next = node
        self._rear = node
        self._size += 1

    def enqueue_front(self, value: T) -> None:
        """Insert an item at the front."""
        node = QueueNode(value)
        node.next = self._front
        if self._front is None:
            self._rear = node
        else:
            self._front.prev = node
        self._front = node
        self._size += 1

    def dequeue(self) -> T:
        """Remove the front item."""
        node = self._front
        if node is None:
            raise IndexError("Queue is empty")
        self._front = node.next
        if self._front is None:
            self._rear = None
        else:
            self._front.prev = None
        node.next = None
        self._size -= 1
        return node.value

    def dequeue_back(self) -> T:
        """Remove the rear item."""
        node = self._rear
        if node is None:
            raise IndexError("Queue is empty")
        self._rear = node.prev
        if self._rear is None:
            self._front = None
        else:
            self._rear.next = None
        node.prev = None
        self._size -= 1
        return node.value

    def peek(self) -> T:
        if self._front is None:
            raise IndexError("Queue is empty")
        return self._front.value

    def peek_back(self) -> T:
        if self._rear is None:
            raise IndexError("Queue is empty")
        return self._rear.value
