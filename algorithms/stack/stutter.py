"""
Stutter

Replace every value in a stack with two occurrences of that value.
Two approaches: one using an auxiliary stack, one using an auxiliary queue.

Reference: https://en.wikipedia.org/wiki/Stack_(abstract_data_type)

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from collections import deque
from typing import TypeVar

from algorithms.data_structures.stack import (
    MutableStack,
    push,
    stack_values,
)

from ._edit import in_place

T = TypeVar("T")


def _check_capacity(stack: MutableStack[T]) -> None:
    if (
        isinstance(stack, deque)
        and stack.maxlen is not None
        and 2 * len(stack) > stack.maxlen
    ):
        raise ValueError("The deque cannot hold the duplicated values")


@in_place
def first_stutter(stack: MutableStack[T]) -> MutableStack[T]:
    """Stutter a stack using an auxiliary stack.

    Args:
        stack: A mutable stack, list or deque.

    Returns:
        The stack with each value duplicated.

    Examples:
        >>> first_stutter([3, 7, 1, 14, 9])
        [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    """
    _check_capacity(stack)
    storage_stack = [stack.pop() for _ in range(len(stack))]
    while storage_stack:
        value = storage_stack.pop()
        push(stack, value)
        push(stack, value)
    return stack


@in_place
def second_stutter(stack: MutableStack[T]) -> MutableStack[T]:
    """Stutter a stack using an auxiliary queue.

    Args:
        stack: A mutable stack, list or deque.

    Returns:
        The stack with each value duplicated.

    Examples:
        >>> second_stutter([3, 7, 1, 14, 9])
        [3, 3, 7, 7, 1, 1, 14, 14, 9, 9]
    """
    _check_capacity(stack)
    queue = deque(stack_values(stack))
    for _ in range(len(stack)):
        stack.pop()
    while queue:
        value = queue.popleft()
        push(stack, value)
        push(stack, value)
    return stack
