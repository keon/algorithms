"""
Stack Abstract Data Type

Implementations of the stack ADT using both a resizable array and a
linked list. Both support push, pop, peek, is_empty, len, iter, and str.

Reference: https://en.wikipedia.org/wiki/Stack_(abstract_data_type)

Complexity:
    Time:  O(1) for push/pop/peek (amortized for ArrayStack)
    Space: O(n)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections import deque
from collections.abc import Callable, Iterator, Sequence
from typing import Generic, Protocol, TypeAlias, TypeVar, cast, runtime_checkable

T = TypeVar("T")


@runtime_checkable
class StackLike(Protocol[T]):
    """A stack whose iterator visits the top first without popping it."""

    def __iter__(self) -> Iterator[T]: ...
    def __len__(self) -> int: ...
    def push(self, value: T, /) -> None: ...
    def pop(self) -> T: ...
    def peek(self) -> T: ...


StackInput: TypeAlias = StackLike[T] | Sequence[T]
MutableStack: TypeAlias = StackLike[T] | list[T] | deque[T]
StackFactory: TypeAlias = Callable[[], MutableStack[T]]


def check_stack_order(stack: object) -> None:
    """Priority queues expose the same method names but remove in priority order."""
    from .priority_queue import HeapPriorityQueue, PriorityQueue

    if isinstance(stack, (PriorityQueue, HeapPriorityQueue)):
        raise TypeError("A priority queue cannot preserve stack order")


def stack_values(stack: StackInput[T]) -> list[T]:
    """Snapshot values from bottom to top. Sequences keep the top on the right."""
    check_stack_order(stack)
    values = list(stack)
    if isinstance(stack, StackLike):
        values.reverse()
    return values


def top_first(stack: StackInput[T]) -> Iterator[T]:
    """Return the pop order without changing the source."""
    check_stack_order(stack)
    if isinstance(stack, StackLike):
        return iter(stack)
    return reversed(stack)


def push(stack: MutableStack[T], value: T) -> None:
    """Push onto a native stack or the right end of a list or deque."""
    if isinstance(stack, (list, deque)):
        stack.append(value)
    else:
        stack.push(value)


def peek(stack: MutableStack[T]) -> T:
    if isinstance(stack, (list, deque)):
        return stack[-1]
    return stack.peek()


class AbstractStack(ABC, Generic[T]):
    """Abstract base class for stack implementations."""

    def __init__(self) -> None:
        self._top = -1

    def __len__(self) -> int:
        return self._top + 1

    def __str__(self) -> str:
        result = " ".join(map(str, self))
        return "Top-> " + result

    def is_empty(self) -> bool:
        """Check if the stack is empty.

        Returns:
            True if the stack has no elements.
        """
        return self._top == -1

    @abstractmethod
    def __iter__(self) -> Iterator[T]:
        pass

    @abstractmethod
    def push(self, value: T) -> None:
        pass

    @abstractmethod
    def pop(self) -> T:
        pass

    @abstractmethod
    def peek(self) -> T:
        pass


class ArrayStack(AbstractStack[T]):
    """Stack implemented with a dynamic array.

    Examples:
        >>> s = ArrayStack()
        >>> s.push(1)
        >>> s.pop()
        1
    """

    def __init__(self, size: int = 10) -> None:
        """Initialize with a resizable array.

        Args:
            size: Initial capacity of the underlying array.
        """
        if size < 0:
            raise ValueError("Initial capacity cannot be negative")
        super().__init__()
        self._array: list[T | None] = [None] * size

    @classmethod
    def from_stack(cls, stack: StackInput[T]) -> ArrayStack[T]:
        """Copy a stack without changing its removal order."""
        result = cls()
        for value in stack_values(stack):
            result.push(value)
        return result

    def __iter__(self) -> Iterator[T]:
        for index in range(self._top, -1, -1):
            yield cast(T, self._array[index])

    def push(self, value: T) -> None:
        """Push a value onto the stack.

        Args:
            value: The value to push.
        """
        self._top += 1
        if self._top == len(self._array):
            self._expand()
        self._array[self._top] = value

    def pop(self) -> T:
        """Remove and return the top element.

        Returns:
            The top element.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        value = cast(T, self._array[self._top])
        self._array[self._top] = None
        self._top -= 1
        return value

    def peek(self) -> T:
        """Return the top element without removing it.

        Returns:
            The top element.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return cast(T, self._array[self._top])

    def _expand(self) -> None:
        """Double the size of the underlying array."""
        self._array += [None] * max(1, len(self._array))


class StackNode(Generic[T]):
    """A single node in a linked-list-based stack."""

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: StackNode[T] | None = None

    @property
    def val(self) -> T:
        """Expose the payload for linked list queries."""
        return self.value

    @val.setter
    def val(self, value: T) -> None:
        self.value = value


class LinkedListStack(AbstractStack[T]):
    """Stack implemented with a singly linked list.

    Examples:
        >>> s = LinkedListStack()
        >>> s.push(1)
        >>> s.pop()
        1
    """

    def __init__(self) -> None:
        super().__init__()
        self.head: StackNode[T] | None = None

    @classmethod
    def from_stack(cls, stack: StackInput[T]) -> LinkedListStack[T]:
        """Copy a stack without changing its removal order."""
        result = cls()
        for value in stack_values(stack):
            result.push(value)
        return result

    def __iter__(self) -> Iterator[T]:
        probe = self.head
        while probe is not None:
            yield probe.value
            probe = probe.next

    def push(self, value: T) -> None:
        """Push a value onto the stack.

        Args:
            value: The value to push.
        """
        node = StackNode(value)
        node.next = self.head
        self.head = node
        self._top += 1

    def pop(self) -> T:
        """Remove and return the top element.

        Returns:
            The top element.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.head is None:
            raise IndexError("Stack is empty")
        value = self.head.value
        self.head = self.head.next
        self._top -= 1
        return value

    def peek(self) -> T:
        """Return the top element without removing it.

        Returns:
            The top element.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.head is None:
            raise IndexError("Stack is empty")
        return self.head.value
