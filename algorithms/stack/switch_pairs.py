"""
Switch Pairs

Switch successive pairs of values in a stack starting from the bottom.
If there is an odd number of values, the top element is not moved.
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

from ._edit import reorder

T = TypeVar("T")


@reorder
def first_switch_pairs(stack: MutableStack[T]) -> MutableStack[T]:
    """Switch successive pairs using an auxiliary stack.

    Args:
        stack: A mutable stack, list or deque.

    Returns:
        The same stack with pairs swapped. An OrderedStack yields a separate
        ArrayStack so the source keeps its sorted invariant.

    Examples:
        >>> first_switch_pairs([3, 8, 17, 9, 1, 10])
        [8, 3, 9, 17, 10, 1]
    """
    storage_stack = [stack.pop() for _ in range(len(stack))]
    while storage_stack:
        first = storage_stack.pop()
        if storage_stack:
            push(stack, storage_stack.pop())
        push(stack, first)
    return stack


@reorder
def second_switch_pairs(stack: MutableStack[T]) -> MutableStack[T]:
    """Switch successive pairs using an auxiliary queue.

    Args:
        stack: A mutable stack, list or deque.

    Returns:
        The same stack with pairs swapped. An OrderedStack yields a separate
        ArrayStack so the source keeps its sorted invariant.

    Examples:
        >>> second_switch_pairs([3, 8, 17, 9, 1, 10])
        [8, 3, 9, 17, 10, 1]
    """
    queue = deque(stack_values(stack))
    for _ in range(len(stack)):
        stack.pop()
    while queue:
        first = queue.popleft()
        if queue:
            push(stack, queue.popleft())
        push(stack, first)
    return stack
