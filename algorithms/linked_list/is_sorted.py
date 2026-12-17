"""
Is Sorted Linked List

Given a linked list, determine whether the list is sorted in non-decreasing
order. An empty list is considered sorted.

Reference: https://en.wikipedia.org/wiki/Linked_list

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from algorithms.data_structures.linked_list import (
    LinkedListNodeLike,
    iter_nodes,
)
from algorithms.data_structures.linked_list import ListNode as ListNode


def is_sorted(head: LinkedListNodeLike[int] | None) -> bool:
    """Check if a linked list is sorted in non-decreasing order.

    Args:
        head: Head node of the linked list (must have .val and .next attrs).

    Returns:
        True if the list is sorted or empty, False otherwise.

    Examples:
        >>> is_sorted(None)
        True
    """
    previous = None
    ordered = True
    for node in iter_nodes(head):
        if previous is not None and previous.val > node.val:
            ordered = False
        previous = node
    return ordered
