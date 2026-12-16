"""
Kth to Last Element

Find the kth to last element of a singly linked list. Three approaches are
provided: eval-based, dictionary-based, and two-pointer iterative.

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity (two-pointer):
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode
from algorithms.data_structures.linked_list import OptionalNode as Node

__all__ = ["Node", "kth_to_last_eval", "kth_to_last_dict", "kth_to_last"]

T = TypeVar("T")


def kth_to_last_eval(head: ListNode[T] | None, k: int) -> ListNode[T] | bool:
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

    while head:
        seeker: ListNode[T] | None = head
        for _ in range(k):
            if seeker is None:
                return False
            seeker = seeker.next
        if seeker is None:
            return head
        head = head.next

    return False


def kth_to_last_dict(head: ListNode[T] | None, k: int) -> ListNode[T] | bool:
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
    index_map: dict[int, ListNode[T]] = {}
    count = 0
    while head:
        index_map[count] = head
        head = head.next
        count += 1
    return len(index_map) - k in index_map and index_map[len(index_map) - k]


def kth_to_last(head: ListNode[T] | None, k: int) -> ListNode[T] | bool:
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
    ahead: ListNode[T] | None = head
    behind: ListNode[T] | None = head
    for _ in range(1, k + 1):
        if ahead is None:
            raise IndexError
        ahead = ahead.next
    while ahead:
        ahead = ahead.next
        assert behind is not None
        behind = behind.next
    assert behind is not None
    return behind
