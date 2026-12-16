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

from typing import TypeVar, overload

from algorithms.data_structures.linked_list import LinkedListNodeLike, ListNode
from algorithms.data_structures.linked_list import OptionalNode as Node

from .first_cyclic_node import first_cyclic_node

__all__ = ["Node", "intersection"]

T = TypeVar("T")


@overload
def intersection(
    h1: ListNode[T] | None, h2: ListNode[T] | None
) -> ListNode[T] | None: ...


@overload
def intersection(
    h1: LinkedListNodeLike[T] | None, h2: LinkedListNodeLike[T] | None
) -> LinkedListNodeLike[T] | None: ...


def intersection(
    h1: LinkedListNodeLike[T] | None, h2: LinkedListNodeLike[T] | None
) -> LinkedListNodeLike[T] | None:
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
    entry1 = first_cyclic_node(h1)
    entry2 = first_cyclic_node(h2)
    if entry1 is not entry2:
        if entry1 is None or entry2 is None:
            return None
        # Different entries into a shared ring have no unique "first" node.
        # Choose the first common node encountered from h1.
        node = entry1.next
        while node is not entry1:
            if node is entry2:
                return entry1
            assert node is not None
            node = node.next
        return None

    # Stop at the common cycle entry (or None) as if it were the end.
    left, right = h1, h2
    while left is not right:
        if left is entry1:
            left = h2
        else:
            assert left is not None
            left = left.next
        if right is entry2:
            right = h1
        else:
            assert right is not None
            right = right.next
    return left
