"""Stable min-priority queues backed by a sorted array or a binary heap.

Insertion and removal cost O(n) and O(1) in the sorted array, or O(log n)
each in the heap. Equal priorities leave in insertion order.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from itertools import count
from typing import Generic, TypeVar, cast, overload

from ._ordering import Comparable
from .heap import HeapFactory, HeapStorage, heap_peek, heap_pop, heap_push, new_heap

T = TypeVar("T")
P = TypeVar("P")
K = TypeVar("K", bound=Comparable)


def _priority(item: T, priority: Comparable | None) -> Comparable:
    # Only the implicit-priority form requires an orderable payload.
    return cast(Comparable, item) if priority is None else priority


class PriorityQueueNode(Generic[T]):
    """A node holding a payload and its priority."""

    def __init__(self, data: T, priority: Comparable) -> None:
        self.data = data
        self.priority = priority

    def __repr__(self) -> str:
        return f"{self.data}: {self.priority}"


def _entries(
    items: Iterable[T] | None, priorities: Iterable[Comparable | None] | None
) -> Iterator[tuple[T, Comparable | None]]:
    if items is None:
        items = ()
    if priorities is None:
        for item in items:
            yield item, None
    else:
        yield from zip(items, priorities, strict=True)


class PriorityQueue(Generic[T]):
    """A sorted array with the smallest priority at the end.

    >>> pq = PriorityQueue([3, 1, 2])
    >>> pq.pop()
    1
    >>> pq.size()
    2
    """

    priority_queue_list: list[PriorityQueueNode[T]]

    @overload
    def __init__(self, items: None = None, priorities: None = None) -> None: ...

    @overload
    def __init__(
        self: PriorityQueue[K],
        items: Iterable[K],
        priorities: Iterable[Comparable | None] | None = None,
    ) -> None: ...

    @overload
    def __init__(
        self, items: Iterable[T], priorities: Iterable[Comparable]
    ) -> None: ...

    def __init__(
        self: PriorityQueue[P],
        items: Iterable[P] | None = None,
        priorities: Iterable[Comparable | None] | None = None,
    ) -> None:
        self.priority_queue_list = []
        for item, priority in _entries(items, priorities):
            self.push(item, _priority(item, priority))

    def __repr__(self) -> str:
        return f"PriorityQueue({self.priority_queue_list!r})"

    def __len__(self) -> int:
        return len(self.priority_queue_list)

    def __iter__(self) -> Iterator[T]:
        """Visit payloads in removal order without draining the queue."""
        for node in reversed(self.priority_queue_list):
            yield node.data

    def size(self) -> int:
        return len(self)

    def is_empty(self) -> bool:
        return not len(self)

    @overload
    def push(
        self: PriorityQueue[K], item: K, priority: Comparable | None = None
    ) -> None: ...

    @overload
    def push(self, item: T, priority: Comparable) -> None: ...

    def push(
        self: PriorityQueue[P], item: P, priority: Comparable | None = None
    ) -> None:
        node = PriorityQueueNode(item, _priority(item, priority))
        for index, current in enumerate(self.priority_queue_list):
            # Insert before older ties, which are popped from the right.
            if not node.priority < current.priority:
                self.priority_queue_list.insert(index, node)
                return
        self.priority_queue_list.append(node)

    def peek(self) -> T:
        return self.priority_queue_list[-1].data

    def pop(self) -> T:
        return self.priority_queue_list.pop().data

    # As heap storage, the item itself provides the ordering key.
    insert = push
    remove_min = pop


class HeapPriorityQueue(Generic[T]):
    """Binary heap with FIFO tie breaking, including for noncomparable payloads.

    >>> queue = HeapPriorityQueue(["first", "second"], [2, 2])
    >>> list(queue)
    ['first', 'second']
    """

    _heap: HeapStorage[tuple[Comparable, int, T]]

    @overload
    def __init__(
        self,
        items: None = None,
        priorities: None = None,
        *,
        heap_factory: HeapFactory[tuple[Comparable, int, T]] = ...,
    ) -> None: ...

    @overload
    def __init__(
        self: HeapPriorityQueue[K],
        items: Iterable[K],
        priorities: Iterable[Comparable | None] | None = None,
        *,
        heap_factory: HeapFactory[tuple[Comparable, int, K]] = ...,
    ) -> None: ...

    @overload
    def __init__(
        self,
        items: Iterable[T],
        priorities: Iterable[Comparable],
        *,
        heap_factory: HeapFactory[tuple[Comparable, int, T]] = ...,
    ) -> None: ...

    def __init__(
        self: HeapPriorityQueue[P],
        items: Iterable[P] | None = None,
        priorities: Iterable[Comparable | None] | None = None,
        *,
        heap_factory: HeapFactory[tuple[Comparable, int, P]] = list,
    ) -> None:
        self._heap = new_heap(heap_factory)
        self._order = count()
        for item, priority in _entries(items, priorities):
            self.push(item, _priority(item, priority))

    def __len__(self) -> int:
        return len(self._heap)

    def __iter__(self) -> Iterator[T]:
        """Iterate in O(n log n) time without altering the heap."""
        for _, _, item in sorted(self._heap):
            yield item

    def size(self) -> int:
        return len(self)

    def is_empty(self) -> bool:
        return not len(self)

    @overload
    def push(
        self: HeapPriorityQueue[K], item: K, priority: Comparable | None = None
    ) -> None: ...

    @overload
    def push(self, item: T, priority: Comparable) -> None: ...

    def push(
        self: HeapPriorityQueue[P], item: P, priority: Comparable | None = None
    ) -> None:
        key = _priority(item, priority)
        heap_push(self._heap, (key, next(self._order), item))

    def peek(self) -> T:
        return heap_peek(self._heap)[2]

    def pop(self) -> T:
        return heap_pop(self._heap)[2]

    insert = push
    remove_min = pop
