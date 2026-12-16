"""
Reverse Linked List

Reverse a singly linked list. Both iterative and recursive solutions are
provided.

Reference: https://leetcode.com/problems/reverse-linked-list/

Complexity:
    Time:  O(n)
    Space: O(1) iterative, O(n) recursive
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode

from ._links import finish, open_ring, tail_of

T = TypeVar("T")


def reverse_list(head: ListNode[T] | None) -> ListNode[T] | None:
    """Reverse a singly linked list iteratively.

    Args:
        head: Head node of the linked list (must have .next attr).

    Returns:
        The new head of the reversed list.

    Examples:
        >>> reverse_list(None) is None
        True
    """
    circular = open_ring(tail_of(head))
    return finish(_reverse(head), circular)


def _reverse(head: ListNode[T] | None) -> ListNode[T] | None:
    previous = None
    while head is not None:
        following = head.next
        head.next = previous
        previous, head = head, following
    return previous


def reverse_list_recursive(head: ListNode[T] | None) -> ListNode[T] | None:
    """Reverse a singly linked list recursively.

    Args:
        head: Head node of the linked list (must have .next attr).

    Returns:
        The new head of the reversed list.

    Examples:
        >>> reverse_list_recursive(None) is None
        True
    """
    tail = tail_of(head)
    if head is None or tail is None:
        return None
    circular = tail.next is head

    def visit(node: ListNode[T]) -> None:
        if node is tail:
            return
        following = node.next
        assert following is not None
        visit(following)
        following.next = node

    visit(head)
    head.next = None
    return finish(tail, circular)
