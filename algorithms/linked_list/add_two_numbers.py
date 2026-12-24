"""
Add Two Numbers (Linked List)

Given two linked lists representing non-negative integers with
digits stored in reverse order, add the two numbers and return the sum as a
linked list.

Reference: https://leetcode.com/problems/add-two-numbers/

Complexity:
    Time:  O(max(m, n))
    Space: O(max(m, n))
"""

from __future__ import annotations

from itertools import zip_longest

from algorithms.data_structures.linked_list import (
    LinkedListNodeLike,
    ListNode,
    iter_nodes,
)
from algorithms.data_structures.linked_list import Node as Node


def add_two_numbers(
    left: LinkedListNodeLike[int] | None, right: LinkedListNodeLike[int] | None
) -> ListNode[int]:
    """Add two numbers represented as reversed linked lists.

    Args:
        left: Head of the first number's linked list.
        right: Head of the second number's linked list.

    Returns:
        Head of a fresh linear sum. Empty inputs represent zero.

    Examples:
        >>> # (2 -> 4 -> 3) + (5 -> 6 -> 4) = (7 -> 0 -> 8)
        >>> l1 = Node(2); l1.next = Node(4); l1.next.next = Node(3)
        >>> l2 = Node(5); l2.next = Node(6); l2.next.next = Node(4)
        >>> convert_to_str(add_two_numbers(l1, l2))
        '708'
    """
    sentinel = current = Node(0)
    carry = 0
    for a, b in zip_longest(iter_nodes(left), iter_nodes(right)):
        total = carry
        for digit in (a, b):
            if digit is not None:
                if not isinstance(digit.val, int) or not 0 <= digit.val <= 9:
                    raise ValueError("Expected decimal digits from 0 to 9")
                total += digit.val
        carry, value = divmod(total, 10)
        current.next = Node(value)
        current = current.next
    if carry or sentinel.next is None:
        current.next = Node(carry)
    assert sentinel.next is not None
    return sentinel.next


def convert_to_list(number: int) -> ListNode[int] | None:
    """Convert a non-negative integer into a reversed linked list.

    Args:
        number: A non-negative integer to convert.

    Returns:
        Head of the reversed linked list, or None if number is negative.

    Examples:
        >>> convert_to_str(convert_to_list(112))
        '211'
    """
    if number < 0:
        return None
    head = Node(0)
    current = head
    remainder = number % 10
    quotient = number // 10

    while quotient != 0:
        current.next = Node(remainder)
        current = current.next
        remainder = quotient % 10
        quotient //= 10
    current.next = Node(remainder)
    return head.next


def convert_to_str(node: LinkedListNodeLike[int] | None) -> str:
    """Convert a linked list of digits to a string.

    Args:
        node: Head of the linked list.

    Returns:
        String representation of the linked list values.

    Examples:
        >>> n = Node(2); n.next = Node(4); n.next.next = Node(3)
        >>> convert_to_str(n)
        '243'
    """
    return "".join(str(item.val) for item in iter_nodes(node))
