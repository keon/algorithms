"""
Remove Range from Linked List

Given a linked list and a start and end index, remove the elements at those
indexes (inclusive) from the list.

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode

from ._links import detach, finish, open_ring, tail_of

T = TypeVar("T")


def remove_range(head: ListNode[T] | None, start: int, end: int) -> ListNode[T] | None:
    """Remove nodes from index start to end (inclusive) from a linked list.

    Args:
        head: Head node of the linked list (must have .next attr).
        start: Starting index of the range to remove.
        end: Ending index of the range to remove (inclusive).

    Returns:
        The (possibly new) head of the modified list.

    Examples:
        >>> remove_range(None, 0, 0) is None
        True
    """
    if start < 0 or end < start:
        raise ValueError("Expected 0 <= start <= end")
    if head is None:
        return None
    circular = open_ring(tail_of(head))
    sentinel = ListNode(head.val, head)
    before = sentinel
    for _ in range(start):
        if before.next is None:
            return finish(head, circular)
        before = before.next
    for _ in range(end - start + 1):
        removed = before.next
        if removed is None:
            break
        before.next = removed.next
        detach(removed)
    return finish(sentinel.next, circular)
