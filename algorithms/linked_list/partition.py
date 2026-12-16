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
    boundary = current = head
    while current and boundary:
        if int(current.val) < x:
            current.val, boundary.val = boundary.val, current.val
            boundary = boundary.next
        current = current.next
