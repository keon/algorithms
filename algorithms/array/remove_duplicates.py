"""
Remove Duplicates

Remove duplicate elements from an array while preserving the original order.
Handles both hashable and unhashable items.

Reference: https://en.wikipedia.org/wiki/Duplicate_code

Complexity:
    Time:  O(n) for hashable items / O(n^2) worst case for unhashable items
    Space: O(n)
"""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def remove_duplicates(array: list[T]) -> list[T]:
    """Remove duplicate elements from an array, preserving order.

    Uses a set for O(1) lookups on hashable items and falls back to
    linear search for unhashable items.

    Args:
        array: Input list potentially containing duplicates.

    Returns:
        New list with duplicates removed, original order preserved.

    Examples:
        >>> remove_duplicates([1, 1, 2, 2, 3])
        [1, 2, 3]
    """
    seen: set[T] = set()
    unhashable: list[T] = []
    unique_array: list[T] = []
    for item in array:
        # A tuple can define __hash__ but contain an unhashable list.
        try:
            hash(item)
        except TypeError:
            if item in unique_array:
                continue
            unhashable.append(item)
        else:
            # A hashable item can equal an earlier unhashable one,
            # for example frozenset({1}) and {1}.
            if item in seen or item in unhashable:
                continue
            seen.add(item)
        unique_array.append(item)
    return unique_array
