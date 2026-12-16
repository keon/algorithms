"""
Partition Linked List

Partition a linked list around a value x so that all nodes with values less
than x come before nodes with values greater than or equal to x.

Reference: https://leetcode.com/problems/partition-list/

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from algorithms.data_structures.linked_list import LegacyListNode, ListNode

from ._links import tail_of


class Node(LegacyListNode[int]):
    def __init__(self, val: int | str = 0) -> None:
        super().__init__(int(val))


def partition(head: ListNode[int] | None, x: int) -> None:
    """Partition a linked list in-place around value x.

    Rearranges nodes so that all nodes with values less than x appear before
    nodes with values greater than or equal to x.

    Args:
        head: Head of the linked list.
        x: The partition value.

    Returns:
        None. The list is modified in-place.

    Examples:
        >>> a = Node(3); b = Node(5); c = Node(1)
        >>> a.next = b; b.next = c
        >>> partition(a, 5)
        >>> a.val, b.val, c.val
        (3, 1, 5)
    """
    # The API keeps the original head, so move values without relinking nodes.
    tail = tail_of(head)
    boundary = current = head
    while current is not None:
        if int(current.val) < x:
            assert boundary is not None
            current.val, boundary.val = boundary.val, current.val
            boundary = boundary.next
        if current is tail:
            break
        current = current.next
