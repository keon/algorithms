"""
Swap Nodes in Pairs

Given a linked list, swap every two adjacent nodes and return the new head.
Only node links are changed, not node values.

Reference: https://leetcode.com/problems/swap-nodes-in-pairs/

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode
from algorithms.data_structures.linked_list import Node as Node

from ._links import finish, open_ring, tail_of

T = TypeVar("T")


def swap_pairs(head: ListNode[T] | None) -> ListNode[T] | None:
    """Swap every two adjacent nodes in a linked list.

    Args:
        head: Head of the linked list.

    Returns:
        The new head after pairwise swapping.

    Examples:
        >>> a = Node(1); b = Node(2); a.next = b
        >>> result = swap_pairs(a)
        >>> result.val
        2
    """
    if head is None:
        return None
    circular = open_ring(tail_of(head))
    sentinel = ListNode(head.val, head)
    current = sentinel
    while current.next is not None and current.next.next is not None:
        first = current.next
        second = current.next.next
        first.next = second.next
        current.next = second
        second.next = first
        current = first
    return finish(sentinel.next, circular)
