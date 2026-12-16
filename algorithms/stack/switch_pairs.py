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
from typing import Any, TypeVar, overload

from algorithms.data_structures.ordered_stack import OrderedStack
from algorithms.data_structures.stack import (
    ArrayStack,
    MutableStack,
    check_stack_order,
    push,
    stack_values,
)

S = TypeVar("S", bound=MutableStack[Any])


@overload
def first_switch_pairs(stack: OrderedStack) -> ArrayStack[int]: ...


@overload
def first_switch_pairs(stack: S) -> S: ...


def first_switch_pairs(stack: MutableStack[Any]) -> MutableStack[Any]:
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
    check_stack_order(stack)
    if isinstance(stack, OrderedStack):
        stack = ArrayStack.from_stack(stack)
    storage_stack = [stack.pop() for _ in range(len(stack))]
    while storage_stack:
        first = storage_stack.pop()
        if storage_stack:
            push(stack, storage_stack.pop())
        push(stack, first)
    return stack


@overload
def second_switch_pairs(stack: OrderedStack) -> ArrayStack[int]: ...


@overload
def second_switch_pairs(stack: S) -> S: ...


def second_switch_pairs(stack: MutableStack[Any]) -> MutableStack[Any]:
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
    if isinstance(stack, OrderedStack):
        stack = ArrayStack()
    else:
        for _ in range(len(stack)):
            stack.pop()
    while queue:
        first = queue.popleft()
        if queue:
            push(stack, queue.popleft())
        push(stack, first)
    return stack
