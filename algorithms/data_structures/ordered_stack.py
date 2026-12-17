"""A stack that keeps the largest integer on top using a second stack.

One push can move all n existing entries, taking O(n) time and auxiliary space.
Reading or removing the largest entry takes O(1) time.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from typing import TypeVar

from .stack import (
    MutableStack,
    StackFactory,
    StackLike,
    check_stack_order,
    peek,
    push,
    top_first,
)

T = TypeVar("T")


class OrderedStack:
    """Maintain ascending order from bottom to top, using any ordinary stack.

    >>> s = OrderedStack()
    >>> s.push(3)
    >>> s.push(1)
    >>> s.push(2)
    >>> s.pop()
    3
    """

    def __init__(self, *, stack_factory: StackFactory[int] = list) -> None:
        self.items = new_lifo(stack_factory)

    def __len__(self) -> int:
        return len(self.items)

    def __iter__(self) -> Iterator[int]:
        return top_first(self.items)

    def size(self) -> int:
        return len(self)

    def is_empty(self) -> bool:
        return not len(self)

    def push(self, item: int) -> None:
        """Move larger elements aside until the new item fits."""
        larger = []
        while self and item < self.peek():
            larger.append(self.pop())
        push(self.items, item)
        while larger:
            push(self.items, larger.pop())

    def pop(self) -> int:
        if not self:
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self) -> int:
        if not self:
            raise IndexError("Stack is empty")
        return peek(self.items)


def new_lifo(factory: StackFactory[T]) -> MutableStack[T]:
    """Require empty, unbounded storage that preserves push order."""
    stack = factory()
    check_stack_order(stack)
    if isinstance(stack, OrderedStack) or not isinstance(
        stack, (list, deque, StackLike)
    ):
        raise TypeError("Expected a LIFO stack factory")
    if len(stack) or (isinstance(stack, deque) and stack.maxlen is not None):
        raise ValueError("Expected an empty unbounded stack")
    return stack
