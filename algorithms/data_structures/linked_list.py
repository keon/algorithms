"""
Linked List Node Definitions

Singly linked, doubly linked and random-pointer nodes. Construction and
conversion preserve circular lists when requested.

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity:
    Time:  O(1) for node creation
    Space: O(1) per node
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from typing import Generic, Protocol, TypeVar, cast, overload, runtime_checkable

T = TypeVar("T")
T_co = TypeVar("T_co", covariant=True)


@runtime_checkable
class LinkedListNodeLike(Protocol[T_co]):
    """Read-only view of a node. Only None means the end of the chain."""

    @property
    def val(self) -> T_co: ...

    @property
    def next(self) -> LinkedListNodeLike[T_co] | None: ...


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


class DoublyLinkedListNode(LegacyListNode[T]):
    """A node with a backward link and interchangeable value and val names."""

    def __init__(self, value: T) -> None:
        super().__init__(value)
        self.prev: ListNode[T] | None = None

    def __setstate__(self, state: dict[str, object]) -> None:
        """Read older pickles which stored the payload under value."""
        if "value" in state and "val" not in state:
            state["val"] = state.pop("value")
        self.__dict__.update(state)


class RandomListNode(LegacyListNode[T]):
    """A node with an independent random pointer and a legacy label alias."""

    def __init__(self, label: T) -> None:
        super().__init__(label)
        self.random: RandomListNode[T] | None = None

    def __setstate__(self, state: dict[str, object]) -> None:
        """Read older pickles which stored the payload under label."""
        if "label" in state and "val" not in state:
            state["val"] = state.pop("label")
        self.__dict__.update(state)

    @property
    def label(self) -> T:
        return self.val

    @label.setter
    def label(self, value: T) -> None:
        self.val = value


N = TypeVar("N", bound=LinkedListNodeLike[object])


class _MutableLink(Protocol[N]):
    next: N | None


def link(previous: N | None, following: N | None) -> None:
    """Join consecutive nodes, including a backward link when present."""
    if previous is not None:
        # Factory nodes must accept links to their own kind. The read-only
        # traversal protocol also allows subclasses with a wider next type.
        cast(_MutableLink[N], previous).next = following
    if following is not None and hasattr(following, "prev"):
        following.prev = previous


@overload
def from_values(
    values: Iterable[T], *, circular: bool = False
) -> ListNode[T] | None: ...


@overload
def from_values(
    values: Iterable[T], node_type: Callable[[T], N], *, circular: bool = False
) -> N | None: ...


def from_values(
    values: Iterable[T],
    node_type: Callable[[T], LinkedListNodeLike[object]] = ListNode,
    *,
    circular: bool = False,
) -> LinkedListNodeLike[object] | None:
    """Build a chain, optionally linking its tail back to its head.

    >>> ring = from_values([1, 2], DoublyLinkedListNode, circular=True)
    >>> ring.prev is ring.next and ring.next.next is ring
    True
    """
    head = tail = None
    for value in values:
        node = node_type(value)
        if head is None:
            head = node
        link(tail, node)
        tail = node
    if circular:
        link(tail, head)
    return head


@overload
def iter_nodes(head: ListNode[T] | None) -> Iterator[ListNode[T]]: ...


@overload
def iter_nodes(
    head: LinkedListNodeLike[T] | None,
) -> Iterator[LinkedListNodeLike[T]]: ...


def iter_nodes(head: LinkedListNodeLike[T] | None) -> Iterator[LinkedListNodeLike[T]]:
    """Walk a chain or one complete lap of a ring using constant space.

    The slow pointer catches a cycle that does not return to the given head.
    """
    slow = current = head
    advance_slow = False
    while current is not None:
        yield current
        current = current.next
        if current is head:
            break
        if advance_slow and slow is not None:
            slow = slow.next
        advance_slow = not advance_slow
        if current is not None and current is slow:
            raise ValueError("Cycle must return to the supplied head")


def to_values(head: LinkedListNodeLike[T] | None) -> list[T]:
    """Read values in order, visiting each node in a ring once."""
    return [node.val for node in iter_nodes(head)]


def _copy_chain(
    head: LinkedListNodeLike[T] | None, factory: Callable[[T], N]
) -> N | None:
    result = tail = None
    for source in iter_nodes(head):
        node = factory(source.val)
        if result is None:
            result = node
        link(tail, node)
        tail = node
        if source.next is head:
            link(tail, result)
    return result


def to_singly_linked(
    head: LinkedListNodeLike[T] | None,
) -> SinglyLinkedListNode[T] | None:
    """Copy the values and ring shape into fresh singly linked nodes."""
    return _copy_chain(head, SinglyLinkedListNode)


def to_doubly_linked(
    head: LinkedListNodeLike[T] | None,
) -> DoublyLinkedListNode[T] | None:
    """Copy the values and ring shape into fresh doubly linked nodes."""
    return _copy_chain(head, DoublyLinkedListNode)
