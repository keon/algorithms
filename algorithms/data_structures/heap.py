"""Min-heaps backed by a one-based array or a linked complete binary tree.

The root is the smallest value. Equal keys are allowed. Both representations
take O(log n) time for insert and remove_min, O(1) for peek and O(n) space.
Iteration visits values in level order without changing the heap.
"""

from __future__ import annotations

import heapq
from abc import ABC, abstractmethod
from collections import deque
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from itertools import islice
from typing import Any, Generic, Protocol, TypeAlias, TypeVar, cast, runtime_checkable


class _Comparable(Protocol):
    def __lt__(self, other: Any, /) -> bool: ...


T = TypeVar("T")
K = TypeVar("K", bound=_Comparable)


@runtime_checkable
class HeapLike(Protocol[T]):
    """Minimum-first storage with non-consuming iteration in any order."""

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[T]: ...
    def insert(self, value: T, /) -> None: ...
    def peek(self) -> T: ...
    def remove_min(self) -> T: ...


HeapStorage: TypeAlias = list[T] | HeapLike[T]
HeapFactory: TypeAlias = Callable[[], HeapStorage[T]]


def new_heap(factory: HeapFactory[T], values: Iterable[T] = ()) -> HeapStorage[T]:
    """Create empty working storage and optionally load it from an iterable."""
    heap = factory()
    if not isinstance(heap, (list, HeapLike)):
        raise TypeError("Expected a list or a min-heap")
    if len(heap):
        raise ValueError("Expected empty heap storage")
    if isinstance(heap, list):
        heap.extend(values)
        heapq.heapify(heap)
    else:
        for value in values:
            heap.insert(value)
    return heap


def heap_push(heap: HeapStorage[T], value: T) -> None:
    if isinstance(heap, list):
        heapq.heappush(heap, value)
    else:
        heap.insert(value)


def heap_pop(heap: HeapStorage[T]) -> T:
    return heapq.heappop(heap) if isinstance(heap, list) else heap.remove_min()


def heap_peek(heap: HeapStorage[T]) -> T:
    return heap[0] if isinstance(heap, list) else heap.peek()


def heap_pushpop(heap: HeapStorage[K], value: K) -> K:
    """Return the least of the new value and the heap, keeping the rest."""
    if isinstance(heap, list):
        return heapq.heappushpop(heap, value)
    if heap and heap.peek() < value:
        result = heap.remove_min()
        heap.insert(value)
        return result
    return value


class AbstractHeap(ABC, Generic[K]):
    """Legacy interface for heaps with index-based percolation."""

    @abstractmethod
    def perc_up(self, index: int) -> None:
        """Move an element up to restore heap order."""

    @abstractmethod
    def insert(self, val: K) -> None:
        """Insert a value."""

    @abstractmethod
    def perc_down(self, index: int) -> None:
        """Move an element down to restore heap order."""

    @abstractmethod
    def min_child(self, index: int) -> int:
        """Return the index of the smaller child."""

    @abstractmethod
    def remove_min(self) -> K:
        """Remove and return the minimum."""


class BinaryHeap(AbstractHeap[K]):
    """One-based array with a sentinel at index zero and O(n) construction.

    >>> heap = BinaryHeap()
    >>> heap.insert(5)
    >>> heap.insert(3)
    >>> heap.remove_min()
    3
    """

    def __init__(self, values: Iterable[K] = ()) -> None:
        # Preserve the original public layout. Never read slot zero as a key.
        self.heap = [cast(K, 0), *values]
        self.current_size = len(self.heap) - 1
        for index in range(self.current_size // 2, 0, -1):
            self.perc_down(index)

    def __len__(self) -> int:
        return self.current_size

    def __iter__(self) -> Iterator[K]:
        return islice(self.heap, 1, None)

    def is_empty(self) -> bool:
        return not self.current_size

    def peek(self) -> K:
        if not self.current_size:
            raise IndexError("Heap is empty")
        return self.heap[1]

    def perc_up(self, index: int) -> None:
        if not 1 <= index <= self.current_size:
            raise IndexError("Invalid heap index")
        while index > 1:
            parent = index // 2
            if not self.heap[index] < self.heap[parent]:
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def insert(self, val: K) -> None:
        self.heap.append(val)
        self.current_size += 1
        self.perc_up(self.current_size)

    def min_child(self, index: int) -> int:
        child = 2 * index
        if index < 1 or child > self.current_size:
            raise IndexError("No child at this heap index")
        if child < self.current_size and self.heap[child + 1] < self.heap[child]:
            child += 1
        return child

    def perc_down(self, index: int) -> None:
        if not 1 <= index <= self.current_size:
            raise IndexError("Invalid heap index")
        while 2 * index <= self.current_size:
            child = self.min_child(index)
            if not self.heap[child] < self.heap[index]:
                break
            self.heap[child], self.heap[index] = self.heap[index], self.heap[child]
            index = child

    def remove_min(self) -> K:
        result = self.peek()
        last = self.heap.pop()
        self.current_size -= 1
        if self.current_size:
            self.heap[1] = last
            self.perc_down(1)
        return result


@dataclass
class HeapNode(Generic[K]):
    """One node of a linked heap, also readable by binary tree traversals."""

    val: K
    left: HeapNode[K] | None = None
    right: HeapNode[K] | None = None


class LinkedHeap(Generic[K]):
    """Complete binary heap with explicit children and no array of nodes.

    >>> heap = LinkedHeap([5, 1, 3])
    >>> list(heap)
    [1, 5, 3]
    >>> heap.remove_min()
    1
    """

    def __init__(self, values: Iterable[K] = ()) -> None:
        self.root: HeapNode[K] | None = None
        self.current_size = 0
        for value in values:
            self.insert(value)

    def __len__(self) -> int:
        return self.current_size

    def __iter__(self) -> Iterator[K]:
        if self.root is None:
            return
        pending = deque([self.root])
        while pending:
            node = pending.popleft()
            yield node.val
            if node.left is not None:
                pending.append(node.left)
            if node.right is not None:
                pending.append(node.right)

    def is_empty(self) -> bool:
        return self.root is None

    def peek(self) -> K:
        if self.root is None:
            raise IndexError("Heap is empty")
        return self.root.val

    def _path(self, index: int) -> list[HeapNode[K]]:
        """Follow a one-based position's bits after the leading root bit."""
        node = self.root
        assert node is not None
        path = [node]
        for bit in bin(index)[3:]:
            node = node.left if bit == "0" else node.right
            assert node is not None
            path.append(node)
        return path

    def insert(self, val: K) -> None:
        position = self.current_size + 1
        if self.root is None:
            self.root = HeapNode(val)
        else:
            # Carry the larger key down the path to the first vacant slot.
            path = self._path(position // 2)
            for node in path:
                if val < node.val:
                    node.val, val = val, node.val
            parent = path[-1]
            if position % 2:
                parent.right = HeapNode(val)
            else:
                parent.left = HeapNode(val)
        self.current_size = position

    def remove_min(self) -> K:
        result = self.peek()
        if self.current_size == 1:
            self.root = None
            self.current_size = 0
            return result

        parent = self._path(self.current_size // 2)[-1]
        if self.current_size % 2:
            last, parent.right = parent.right, None
        else:
            last, parent.left = parent.left, None
        assert last is not None
        self.current_size -= 1
        node = self.root
        assert node is not None
        while node.left is not None:
            child = node.left
            if node.right is not None and node.right.val < child.val:
                child = node.right
            if not child.val < last.val:
                break
            node.val = child.val
            node = child
        node.val = last.val
        return result
