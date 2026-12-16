"""
First Cyclic Node

Given a linked list, find the first node of a cycle in it using Floyd's
cycle-finding algorithm (Tortoise and Hare).

Reference: https://en.wikipedia.org/wiki/Cycle_detection#Floyd's_tortoise_and_hare

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar, overload

from algorithms.data_structures.linked_list import LinkedListNodeLike, ListNode
from algorithms.data_structures.linked_list import Node as Node

T = TypeVar("T")


@overload
def first_cyclic_node(head: ListNode[T] | None) -> ListNode[T] | None: ...


@overload
def first_cyclic_node(
    head: LinkedListNodeLike[T] | None,
) -> LinkedListNodeLike[T] | None: ...


def first_cyclic_node(
    head: LinkedListNodeLike[T] | None,
) -> LinkedListNodeLike[T] | None:
    """Find the first node of a cycle in the linked list.

    Args:
        head: Head of the linked list.

    Returns:
        The first node in the cycle, or None if there is no cycle.

    Examples:
        >>> a = Node(1); b = Node(2); c = Node(3)
        >>> a.next = b; b.next = c; c.next = b
        >>> first_cyclic_node(a).val
        2
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        assert slow is not None
        slow = slow.next
        fast = fast.next.next
        if fast is slow:
            break
    else:
        return None

    slow = head
    while slow is not fast:
        assert slow is not None and fast is not None
        slow, fast = slow.next, fast.next
    return slow
