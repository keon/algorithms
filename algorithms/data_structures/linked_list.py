"""
Linked List Node Definitions

Basic node classes for singly and doubly linked lists, serving as foundational
building blocks for linked list algorithms.

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity:
    Time:  O(1) for node creation
    Space: O(1) per node
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar, cast, overload

T = TypeVar("T")


@dataclass
class ListNode(Generic[T]):
    """A node in a singly linked list.

    Attributes:
        val: The value stored in this node.
        next: Reference to the next node.

    Examples:
        >>> head = ListNode(1, ListNode(2, ListNode(3)))
        >>> head.val
        1
        >>> head.next.val
        2
    """

    val: T
    next: ListNode[T] | None = None

    @overload
    def __init__(self: ListNode[int], *, next: ListNode[T] | None = None) -> None: ...

    @overload
    def __init__(self, val: T, next: ListNode[T] | None = None) -> None: ...

    def __init__(self, val: T | int = 0, next: ListNode[T] | None = None) -> None:
        # Only the integer specialization supports the original zero default.
        self.val = cast(T, val)
        self.next = next

    @property
    def value(self) -> T:
        """Alias used by SinglyLinkedListNode."""
        return self.val

    @value.setter
    def value(self, value: T) -> None:
        self.val = value


class LegacyListNode(ListNode[T]):
    """Preserve identity comparisons and hashing for older node classes."""

    def __eq__(self, other: object) -> bool:
        return self is other

    __hash__ = object.__hash__


class Node(LegacyListNode[T]):
    """Compatibility constructor for algorithms that accepted Node(x=...)."""

    def __init__(self, x: T) -> None:
        super().__init__(x)


class OptionalNode(LegacyListNode[object]):
    """Compatibility constructor for algorithms that defaulted val to None."""

    def __init__(self, val: object = None) -> None:
        super().__init__(val)


class SinglyLinkedListNode(LegacyListNode[T]):
    """A node in a singly linked list.

    Attributes:
        value: The value stored in the node.
        next: Reference to the next node, or None.
    """

    def __init__(self, value: T) -> None:
        super().__init__(value)


class DoublyLinkedListNode:
    """A node in a doubly linked list.

    Attributes:
        value: The value stored in the node.
        next: Reference to the next node, or None.
        prev: Reference to the previous node, or None.
    """

    def __init__(self, value: object) -> None:
        self.value = value
        self.next: DoublyLinkedListNode | None = None
        self.prev: DoublyLinkedListNode | None = None
