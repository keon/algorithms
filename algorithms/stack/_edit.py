"""Common result types for stack edits that preserve the input container."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from functools import update_wrapper
from typing import Protocol, TypeVar, overload

from algorithms.data_structures.ordered_stack import OrderedStack
from algorithms.data_structures.stack import (
    ArrayStack,
    LinkedListStack,
    MutableStack,
    StackLike,
    check_stack_order,
)

T = TypeVar("T")
R = TypeVar("R", bound=StackLike[int])
R_co = TypeVar("R_co", bound=StackLike[int], covariant=True)


class _Edit(Protocol):
    """An implementation must handle every item type and return its input."""

    def __call__(self, stack: MutableStack[T]) -> MutableStack[T]: ...


class StackEdit(Protocol[R_co]):
    """Only ordered inputs have an operation-specific result type."""

    @overload
    def __call__(self, stack: OrderedStack) -> R_co: ...
    @overload
    def __call__(self, stack: list[T]) -> list[T]: ...
    @overload
    def __call__(self, stack: deque[T]) -> deque[T]: ...
    @overload
    def __call__(self, stack: ArrayStack[T]) -> ArrayStack[T]: ...
    @overload
    def __call__(self, stack: LinkedListStack[T]) -> LinkedListStack[T]: ...
    @overload
    def __call__(self, stack: StackLike[T]) -> StackLike[T]: ...


def _transform(edit: _Edit, ordered: Callable[[OrderedStack], R]) -> StackEdit[R]:
    """Preserve the input type except when an ordered stack needs a copy."""

    @overload
    def apply(stack: OrderedStack) -> R: ...
    @overload
    def apply(stack: list[T]) -> list[T]: ...
    @overload
    def apply(stack: deque[T]) -> deque[T]: ...
    @overload
    def apply(stack: ArrayStack[T]) -> ArrayStack[T]: ...
    @overload
    def apply(stack: LinkedListStack[T]) -> LinkedListStack[T]: ...
    @overload
    def apply(stack: StackLike[T]) -> StackLike[T]: ...

    def apply(stack: MutableStack[T]) -> MutableStack[T] | MutableStack[int]:
        check_stack_order(stack)
        if isinstance(stack, OrderedStack):
            return edit(ordered(stack))
        return edit(stack)

    # Keep the public name, signature and executable examples.
    update_wrapper(apply, edit)
    return apply


def in_place(edit: _Edit) -> StackEdit[OrderedStack]:
    return _transform(edit, lambda stack: stack)


def reorder(edit: _Edit) -> StackEdit[ArrayStack[int]]:
    return _transform(edit, ArrayStack.from_stack)
