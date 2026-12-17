"""
Kth to Last Element

Find the kth to last element of a singly linked list. Three approaches are
provided: length-based, dictionary-based, and two-pointer iterative.

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity (two-pointer):
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar, overload

from algorithms.data_structures.linked_list import (
    LinkedListNodeLike,
    ListNode,
    iter_nodes,
)
from algorithms.data_structures.linked_list import OptionalNode as Node

__all__ = ["Node", "kth_to_last_eval", "kth_to_last_dict", "kth_to_last"]

T = TypeVar("T")


@overload
def kth_to_last_eval(head: ListNode[T] | None, k: int) -> ListNode[T] | bool: ...


@overload
def kth_to_last_eval(
    head: LinkedListNodeLike[T] | None, k: int
) -> LinkedListNodeLike[T] | bool: ...


def kth_to_last_eval(
    head: LinkedListNodeLike[T] | None, k: int
) -> LinkedListNodeLike[T] | bool:
    """Find the kth to last element using a safe iterative loop.

    Args:
        head: Head of the linked list.
        k: Position from the end (1-indexed).

    Returns:
        The kth to last node, or False if k is invalid.

    Examples:
        >>> a = Node(1); b = Node(2); a.next = b
        >>> kth_to_last_eval(a, 1).val
        2
    """
    if not isinstance(k, int) or k < 1 or head is None:
        return False

    size = sum(1 for _ in iter_nodes(head))
    if k > size:
        return False
    for _ in range(size - k):
        assert head.next is not None
        head = head.next
    return head


@overload
def kth_to_last_dict(head: ListNode[T] | None, k: int) -> ListNode[T] | bool: ...


@overload
def kth_to_last_dict(
    head: LinkedListNodeLike[T] | None, k: int
) -> LinkedListNodeLike[T] | bool: ...


def kth_to_last_dict(
    head: LinkedListNodeLike[T] | None, k: int
) -> LinkedListNodeLike[T] | bool:
    """Find the kth to last element using a dictionary.

    Args:
        head: Head of the linked list.
        k: Position from the end (1-indexed).

    Returns:
        The kth to last node, or False if k is invalid.

    Examples:
        >>> a = Node(1); b = Node(2); a.next = b
        >>> kth_to_last_dict(a, 1).val
        2
    """
    if not isinstance(k, int) or k < 1 or head is None:
        return False
    index_map = dict(enumerate(iter_nodes(head)))
    return index_map.get(len(index_map) - k, False)


@overload
def kth_to_last(head: ListNode[T] | None, k: int) -> ListNode[T] | bool: ...


@overload
def kth_to_last(
    head: LinkedListNodeLike[T] | None, k: int
) -> LinkedListNodeLike[T] | bool: ...


def kth_to_last(
    head: LinkedListNodeLike[T] | None, k: int
) -> LinkedListNodeLike[T] | bool:
    """Find the kth to last element using two pointers.

    Advances the first pointer k steps ahead, then moves both pointers
    together until the first pointer reaches the end.

    Args:
        head: Head of the linked list.
        k: Position from the end (1-indexed).

    Returns:
        The kth to last node, or False if the list is empty.

    Raises:
        IndexError: If k exceeds the length of the list.

    Examples:
        >>> a = Node(1); b = Node(2); a.next = b
        >>> kth_to_last(a, 1).val
        2
    """
    if not isinstance(k, int) or k < 1 or head is None:
        return False
    behind = head
    count = 0
    for _ in iter_nodes(head):
        count += 1
        if count > k:
            assert behind.next is not None
            behind = behind.next
    if count < k:
        raise IndexError("Position exceeds list length")
    return behind
