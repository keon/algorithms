"""
Intersection of Two Linked Lists

Given two singly linked lists that converge at some node, find and return the
intersecting node. The node identity (not value) is the unique identifier.

Reference: https://leetcode.com/problems/intersection-of-two-linked-lists/

Complexity:
    Time:  O(m + n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode
from algorithms.data_structures.linked_list import OptionalNode as Node

__all__ = ["Node", "intersection"]

T = TypeVar("T")


def intersection(h1: ListNode[T] | None, h2: ListNode[T] | None) -> ListNode[T] | None:
    """Find the intersection node of two linked lists.

    Args:
        h1: Head of the first linked list.
        h2: Head of the second linked list.

    Returns:
        The intersecting node, or None if the lists do not intersect.

    Examples:
        >>> shared = Node(7)
        >>> a = Node(1); a.next = shared
        >>> b = Node(2); b.next = shared
        >>> intersection(a, b).val
        7
    """
    # Switching heads makes both pointers travel the same total distance.
    # Disjoint paths meet at None after traversing both lists.
    left, right = h1, h2
    while left is not right:
        left = left.next if left is not None else h2
        right = right.next if right is not None else h1
    return left
