"""
Rotate List

Given a linked list, rotate the list to the right by k places, where k is
non-negative.

Reference: https://leetcode.com/problems/rotate-list/

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode

from ._links import finish, measure

T = TypeVar("T")


def rotate_right(head: ListNode[T] | None, k: int) -> ListNode[T] | None:
    """Rotate a linked list to the right by k positions.

    Args:
        head: Head node of the linked list (must have .val and .next attrs).
        k: Number of positions to rotate right (non-negative).

    Returns:
        The new head of the rotated list.

    Examples:
        >>> rotate_right(None, 5) is None
        True
    """
    length, tail = measure(head)
    if head is None or tail is None:
        return None
    circular = tail.next is head
    shift = k % length
    if not shift:
        return head

    new_tail = head
    for _ in range(length - shift - 1):
        assert new_tail.next is not None
        new_tail = new_tail.next
    new_head = new_tail.next
    if circular:
        # Rotating a ring changes only the chosen head.
        return new_head
    tail.next = head
    new_tail.next = None
    return finish(new_head, False)
