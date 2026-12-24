"""
Remove Duplicates from Linked List

Remove duplicate values from an unsorted linked list. Two approaches are
provided: hash-set-based (O(n) time, O(n) space) and runner technique
(O(n^2) time, O(1) space).

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity (hash set):
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode
from algorithms.data_structures.linked_list import OptionalNode as Node

from ._links import detach, finish, open_ring, tail_of

__all__ = ["Node", "remove_dups", "remove_dups_without_set", "remove_dups_wothout_set"]

T = TypeVar("T")


def remove_dups(head: ListNode[T] | None) -> None:
    """Remove duplicates from an unsorted linked list using a hash set.

    Args:
        head: Head of the linked list. Modified in-place.

    Returns:
        None. The list is modified in-place.

    Examples:
        >>> a = Node(1); b = Node(2); c = Node(1)
        >>> a.next = b; b.next = c
        >>> remove_dups(a)
        >>> a.next.val
        2
    """
    circular = open_ring(tail_of(head))
    seen: set[T] = set()
    previous = None
    current = head
    try:
        while current is not None:
            following = current.next
            if current.val in seen:
                assert previous is not None
                previous.next = following
                detach(current)
            else:
                seen.add(current.val)
                previous = current
            current = following
    finally:
        finish(head, circular)


def remove_dups_without_set(head: ListNode[T] | None) -> None:
    """Remove duplicates from an unsorted linked list without extra space.

    Uses a runner pointer to check for duplicates of each node value.

    Args:
        head: Head of the linked list. Modified in-place.

    Returns:
        None. The list is modified in-place.

    Examples:
        >>> a = Node(1); b = Node(2); c = Node(1)
        >>> a.next = b; b.next = c
        >>> remove_dups_without_set(a)
        >>> a.next.val
        2
    """
    circular = open_ring(tail_of(head))
    current = head
    try:
        while current is not None:
            runner = current
            while runner.next is not None:
                candidate = runner.next
                if candidate.val == current.val:
                    runner.next = candidate.next
                    detach(candidate)
                else:
                    runner = candidate
            current = current.next
    finally:
        finish(head, circular)


# Keep the original misspelling available to existing callers.
remove_dups_wothout_set = remove_dups_without_set
