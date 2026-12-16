"""
Valid Parentheses

Determine if a string containing only '(', ')', '{', '}', '[' and ']'
has valid (properly closed and nested) brackets.

Reference: https://leetcode.com/problems/valid-parentheses/

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from algorithms.data_structures.ordered_stack import new_lifo
from algorithms.data_structures.stack import StackFactory, push


def is_valid(s: str, *, stack_factory: StackFactory[str] = list) -> bool:
    """Check if the bracket string is valid.

    Args:
        stack_factory: Construct empty LIFO storage for this call.
        s: A string containing only bracket characters.

    Returns:
        True if the brackets are valid, False otherwise.

    Examples:
        >>> is_valid("()[]{}")
        True
        >>> is_valid("(]")
        False
    """
    stack = new_lifo(stack_factory)
    matching = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in matching.values():
            push(stack, char)
        elif char not in matching or not stack or matching[char] != stack.pop():
            return False
    return not stack
