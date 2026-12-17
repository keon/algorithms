"""
Remove Min from Stack

Remove all occurrences of the minimum, keeping the other values in order.

Reference: https://en.wikipedia.org/wiki/Stack_(abstract_data_type)

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.stack import MutableStack, push, stack_values

S = TypeVar("S", bound=MutableStack[int])


def remove_min(stack: S) -> S:
    """Remove the minimum value from the stack.

    Args:
        stack: A mutable stack, list or deque.

    Returns:
        The stack with the minimum value removed.

    Examples:
        >>> remove_min([2, 8, 3, -6, 7, 3])
        [2, 8, 3, 7, 3]
    """
    values = stack_values(stack)
    if not values:
        return stack
    minimum = min(values)
    for _ in values:
        stack.pop()
    for value in values:
        if value != minimum:
            push(stack, value)
    return stack
