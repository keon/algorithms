"""
Merge Two Sorted Lists

Merge two sorted linked lists into a single sorted list by splicing together
the nodes of the two input lists.

Reference: https://leetcode.com/problems/merge-two-sorted-lists/

Complexity:
    Time:  O(m + n)
    Space: O(1) iterative, O(m + n) recursive
"""

from __future__ import annotations

from algorithms.data_structures.linked_list import ListNode
from algorithms.data_structures.linked_list import Node as Node

from ._links import finish, open_ring, tail_of
from .intersection import intersection


def merge_two_list(
    l1: ListNode[int] | None, l2: ListNode[int] | None
) -> ListNode[int] | None:
    """Merge two sorted linked lists iteratively.

    Args:
        l1: Head of the first sorted list.
        l2: Head of the second sorted list.

    Returns:
        Head of the merged sorted list.

    Examples:
        >>> a = Node(1); a.next = Node(3)
        >>> b = Node(2); b.next = Node(4)
        >>> result = merge_two_list(a, b)
        >>> result.val
        1
    """
    return _merge(l1, l2, recursive=False)


def merge_two_list_recur(
    l1: ListNode[int] | None, l2: ListNode[int] | None
) -> ListNode[int] | None:
    """Merge two sorted linked lists recursively.

    Args:
        l1: Head of the first sorted list.
        l2: Head of the second sorted list.

    Returns:
        Head of the merged sorted list.

    Examples:
        >>> a = Node(1); a.next = Node(3)
        >>> b = Node(2); b.next = Node(4)
        >>> result = merge_two_list_recur(a, b)
        >>> result.val
        1
    """
    return _merge(l1, l2, recursive=True)


def _merge(
    left: ListNode[int] | None,
    right: ListNode[int] | None,
    *,
    recursive: bool,
) -> ListNode[int] | None:
    left_tail, right_tail = tail_of(left), tail_of(right)
    if left_tail is None:
        return right
    if right_tail is None:
        return left
    if (
        left_tail.next is not None
        and right_tail.next is not None
        and intersection(left, right) is not None
    ):
        return left  # Two starting positions on the same ring.

    # Stop before a shared suffix. Equal keys can otherwise cause a shared
    # node to be spliced ahead of its own predecessor.
    shared = intersection(left, right) if left_tail is right_tail else None
    left_ring = open_ring(left_tail)
    right_ring = open_ring(right_tail)
    if recursive:
        try:
            head = _merge_recursive(left, right, shared)
        except RecursionError:
            # The recursive version writes links only on the way back up.
            if left_ring:
                left_tail.next = left
            if right_ring:
                right_tail.next = right
            raise
    else:
        sentinel = current = ListNode(0)
        while left is not shared and right is not shared:
            assert left is not None and right is not None
            if left.val <= right.val:
                current.next = left
                left = left.next
            else:
                current.next = right
                right = right.next
            current = current.next
        current.next = right if left is shared else left
        head = sentinel.next
    return finish(head, left_ring or right_ring)


def _merge_recursive(
    left: ListNode[int] | None,
    right: ListNode[int] | None,
    shared: ListNode[int] | None,
) -> ListNode[int] | None:
    if left is shared:
        return right
    if right is shared:
        return left
    assert left is not None and right is not None
    if left.val <= right.val:
        left.next = _merge_recursive(left.next, right, shared)
        return left
    right.next = _merge_recursive(left, right.next, shared)
    return right
