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

from collections import deque

from algorithms.data_structures.stack import StackInput, stack_values, top_first


def first_is_consecutive(stack: StackInput[int]) -> bool:
    """Check if a stack has consecutive integers using an auxiliary stack.

    Args:
        stack: A top-first stack or a bottom-first sequence.

    Returns:
        True if the values are consecutive from bottom to top.

    Examples:
        >>> first_is_consecutive([3, 4, 5, 6, 7])
        True
        >>> first_is_consecutive([3, 4, 6, 7])
        False
    """
    storage_stack = stack_values(stack)
    while len(storage_stack) > 1:
        if storage_stack.pop() != storage_stack[-1] + 1:
            return False
    return True


def second_is_consecutive(stack: StackInput[int]) -> bool:
    """Check if a stack has consecutive integers using an auxiliary queue.

    Args:
        stack: A top-first stack or a bottom-first sequence.

    Returns:
        True if the values are consecutive from bottom to top.

    Examples:
        >>> second_is_consecutive([3, 4, 5, 6, 7])
        True
        >>> second_is_consecutive([3, 4, 6, 7])
        False
    """
    queue = deque(top_first(stack))
    while len(queue) > 1:
        if queue.popleft() != queue[0] + 1:
            return False
    return True
