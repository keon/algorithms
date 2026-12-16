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

from algorithms.data_structures.linked_list import ListNode

from .reverse import reverse_list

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
    if not head:
        return True
    fast, slow = head.next, head
    while fast and fast.next:
        fast = fast.next.next
        assert slow.next is not None
        slow = slow.next
    second = reverse_list(slow.next)
    node = second
    try:
        while node:
            if head is None or node.val != head.val:
                return False
            node = node.next
            head = head.next
        return True
    finally:
        slow.next = reverse_list(second)


def is_palindrome_stack(head: ListNode[T] | None) -> bool:
    """Check if a linked list is a palindrome using a stack.

    Args:
        head: Head node of the linked list.

    Returns:
        True if the list is a palindrome, False otherwise.

    Examples:
        >>> is_palindrome_stack(None)
        True
    """
    if not head or not head.next:
        return True

    slow = head
    fast: ListNode[T] | None = head
    current: ListNode[T] | None = head
    while fast and fast.next:
        assert slow.next is not None
        fast, slow = fast.next.next, slow.next

    stack = [slow.val]
    while slow.next:
        slow = slow.next
        stack.append(slow.val)

    while stack:
        if current is None or stack.pop() != current.val:
            return False
        current = current.next

    return True


def is_palindrome_dict(head: ListNode[T] | None) -> bool:
    """Check if a linked list is a palindrome using a dictionary of positions.

    Builds a dictionary mapping each value to its list of positions, then
    verifies that positions are symmetric around the center.

    Args:
        head: Head node of the linked list.

    Returns:
        True if the list is a palindrome, False otherwise.

    Examples:
        >>> is_palindrome_dict(None)
        True
    """
    if not head or not head.next:
        return True
    positions: dict[object, list[int]] = {}
    pos = 0
    current: ListNode[T] | None = head
    while current:
        if current.val in positions:
            positions[current.val].append(pos)
        else:
            positions[current.val] = [pos]
        current = current.next
        pos += 1
    checksum = pos - 1
    return all(
        left + right == checksum
        for indices in positions.values()
        for left, right in zip(indices, reversed(indices), strict=True)
    )
