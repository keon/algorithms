"""
Is Consecutive

Check whether a stack contains a sequence of consecutive integers
starting from the bottom. Two approaches are provided: one using an
auxiliary stack, and one using an auxiliary queue.

Reference: https://en.wikipedia.org/wiki/Stack_(abstract_data_type)

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

import collections


def first_is_consecutive(stack: list[int]) -> bool:
    """Check if a stack has consecutive integers using an auxiliary stack.

    Args:
        stack: A list representing a stack (bottom to top).

    Returns:
        True if the values are consecutive from bottom to top.

    Examples:
        >>> first_is_consecutive([3, 4, 5, 6, 7])
        True
        >>> first_is_consecutive([3, 4, 6, 7])
        False
    """
    storage_stack = stack.copy()
    while len(storage_stack) > 1:
        if storage_stack.pop() != storage_stack[-1] + 1:
            return False
    return True


def second_is_consecutive(stack: list[int]) -> bool:
    """Check if a stack has consecutive integers using an auxiliary queue.

    Args:
        stack: A list representing a stack (bottom to top).

    Returns:
        True if the values are consecutive from bottom to top.

    Examples:
        >>> second_is_consecutive([3, 4, 5, 6, 7])
        True
        >>> second_is_consecutive([3, 4, 6, 7])
        False
    """
    queue = collections.deque(stack)
    while len(queue) > 1:
        if queue.popleft() + 1 != queue[0]:
            return False
    return True
