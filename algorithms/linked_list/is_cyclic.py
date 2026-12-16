"""
Linked List Cycle Detection

Given a linked list, determine if it has a cycle using Floyd's Tortoise and
Hare algorithm without extra space.

Reference: https://leetcode.com/problems/linked-list-cycle/

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import LinkedListNodeLike
from algorithms.data_structures.linked_list import ListNode as ListNode
from algorithms.data_structures.linked_list import Node as Node

from .first_cyclic_node import first_cyclic_node

T = TypeVar("T")


def is_cyclic(head: LinkedListNodeLike[T] | None) -> bool:
    """Determine whether a linked list contains a cycle.

    Args:
        head: Head of the linked list.

    Returns:
        True if the list has a cycle, False otherwise.

    Examples:
        >>> a = Node(1); b = Node(2); a.next = b; b.next = a
        >>> is_cyclic(a)
        True
        >>> c = Node(3); c.next = Node(4)
        >>> is_cyclic(c)
        False
    """
    return first_cyclic_node(head) is not None
