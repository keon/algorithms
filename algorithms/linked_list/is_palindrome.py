"""
Palindrome Linked List

Determine whether a singly linked list is a palindrome. Three approaches are
provided: reverse-half, stack-based, and dictionary-based.

Reference: https://leetcode.com/problems/palindrome-linked-list/

Complexity (reverse-half):
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import (
    LinkedListNodeLike,
    ListNode,
    iter_nodes,
)

from ._links import open_ring, tail_of
from .reverse import _reverse

T = TypeVar("T")


def is_palindrome(head: ListNode[T] | None) -> bool:
    """Check if a linked list is a palindrome by reversing the second half.

    Args:
        head: Head node of the linked list (must have .val and .next attrs).

    Returns:
        True if the list is a palindrome, False otherwise.

    Examples:
        >>> is_palindrome(None)
        True
    """
    if head is None:
        return True
    tail = tail_of(head)
    circular = open_ring(tail)
    fast, slow = head.next, head
    while fast is not None and fast.next is not None:
        fast = fast.next.next
        assert slow.next is not None
        slow = slow.next
    # Only next changes temporarily. Existing prev and random links stay intact.
    second = _reverse(slow.next)
    left: ListNode[T] | None = head
    right = second
    try:
        while right is not None:
            assert left is not None
            if right.val != left.val:
                return False
            right, left = right.next, left.next
        return True
    finally:
        slow.next = _reverse(second)
        if circular:
            assert tail is not None
            tail.next = head


def is_palindrome_stack(head: LinkedListNodeLike[T] | None) -> bool:
    """Check if a linked list is a palindrome using a stack.

    Args:
        head: Head node of the linked list.

    Returns:
        True if the list is a palindrome, False otherwise.

    Examples:
        >>> is_palindrome_stack(None)
        True
    """
    stack = [node.val for node in iter_nodes(head)]
    return all(node.val == stack.pop() for node in iter_nodes(head))


def is_palindrome_dict(head: LinkedListNodeLike[T] | None) -> bool:
    """Check if a linked list is a palindrome using a dictionary of positions.

    Index by position so unhashable values also work.

    Args:
        head: Head node of the linked list.

    Returns:
        True if the list is a palindrome, False otherwise.

    Examples:
        >>> is_palindrome_dict(None)
        True
    """
    values = {i: node.val for i, node in enumerate(iter_nodes(head))}
    last = len(values) - 1
    return all(values[i] == values[last - i] for i in range(len(values) // 2))
